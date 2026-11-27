import re

from src.services.idfm_api import request_api_trafic_message
from src.api.domain.core import load_train_ref


def format_trafic_message(line : str="RERA") -> list[str]:
    ref = load_train_ref()
    id_line = ref["line"][line]
    params = {"LineRef": f"STIF:Line::{id_line}:"}

    data = request_api_trafic_message(params)
    format_data = data["Siri"]["ServiceDelivery"]["GeneralMessageDelivery"][0]["InfoMessage"]

    short_messages = [
        msg["MessageText"]["value"]
        for item in format_data
        for msg in item.get("Content", {}).get("Message", [])
        if msg.get("MessageType") == "SHORT_MESSAGE" and "value" in msg.get("MessageText", {})
    ]

    mois = (
        r"janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|"
        r"septembre|octobre|novembre|décembre|decembre"
    )
    jours = r"lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche"

    date_pattern = (
        r"\b\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?\b"  # ex: 27/11, 27/11/2026, 27-11
        r"|\b\d{1,2}(?:er)?\s+(?:" + mois + r")\b"  # ex: 1er novembre, 27 novembre
        r"|\b(?:" + jours + r")\s+\d{1,2}\b"  # ex: vendredi 27
    )

    # INFO: Creation of the pattern ("du" followed by less than 40 char and jusqu'à or "au"
    pattern = re.compile(
        rf"\bjusqu'au\b|\bdu\b.{{1,40}}?\bau\b|{date_pattern}",
        re.IGNORECASE | re.DOTALL,
    )

    filtered_messages = [msg for msg in short_messages if not pattern.search(msg)]

    return filtered_messages

def disruption_on_line(line : str="RERA") -> dict[str,any]:
    line_messages = format_trafic_message(line=line)
    return {"disruption": bool(line_messages), "message": line_messages}
