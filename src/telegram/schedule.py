from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from src.services.telegram_api import api_client
from tools.helpers import is_rer_delay
from src.config import settings

async def run_task_if_delay_rer(bot: Bot):
    """Check for delays on the RER A line and send a message if there are any."""
    payload = {
        "initial_station": "Maisons-Laffitte",
        "line": "RERA",
        "direction": "right_destination",
    }
    if await is_rer_delay(**payload):
        data = await api_client.post_trajet_rer(payload)
        await bot.send_message(
                    chat_id=settings.ALLOWED_CHAT_ID,
                    text=f"{data['taskName']}\n{data['infos']}",
                )

def setup_scheduler(bot: Bot, hour: int, minute: int):
    """Add a scheduled job to check for RER delays at 8 AM Paris time."""
    scheduler = AsyncIOScheduler(timezone="Europe/Paris")
    scheduler.add_job(
        run_task_if_delay_rer,
        trigger="cron",
        hour=hour,
        minute=minute,
        kwargs={"bot": bot}
    )
    scheduler.start()
