# from src.api.domain.core import format_result
# from src.api.domain.rer import compute_rer_route
# from src.api.domain.metro import compute_metro_route

# df = compute_rer_route(initial_station="La Défense", line="rer_a", direction="right_destination")
# df = compute_metro_route(destination="École Vétérinaire de Maisons-Alfort TO Balard", line="metro_8")

# print(df.head())
# print(format_result(df))

import requests
import json

from src.config import settings


HOST = "https://prim.iledefrance-mobilites.fr/"
BASE_URL = "marketplace/v2/navitia/line_reports/lines/line%3AIDFM%3AC01742/line_reports?count=100"
API_KEY = settings.IDFM_API_KEY.get_secret_value()

def request_api_info(params: dict[str,str]) -> dict:
    """Request the IDFM API with the selected lines"""

    headers = {"Accept": "application/json", "apikey": API_KEY}
    response = requests.get(HOST + BASE_URL, params=params, headers=headers, timeout=20)

    # print("URL called :", response.url)
    # print("HTTP status code:", response.status_code)

    # INFO: Insert data inside file
    # with open('src/data/output_payload.json', 'w', encoding="utf-8") as f:
    #     f.write(json.dumps(response.json(), indent=2, ensure_ascii=False))

    return response.json()

# res = request_api_info(params={})
# print(json.dumps(res, indent=2, ensure_ascii=False))

HOST = "https://prim.iledefrance-mobilites.fr/"
BASE_URL = "marketplace/general-message?LineRef=STIF%3ALine%3A%3AC01742%3A&InfoChannelRef=Perturbation"

def request_perturbation_info(params: dict[str,str]) -> dict:
    """Request the IDFM API with the selected lines"""

    headers = {"Accept": "application/json", "apikey": API_KEY}
    response = requests.get(HOST + BASE_URL, params=params, headers=headers, timeout=20)

    # print("URL called :", response.url)
    # print("HTTP status code:", response.status_code)

    # INFO: Insert data inside file
    with open('src/data/output_payload.json', 'w', encoding="utf-8") as f:
        f.write(json.dumps(response.json(), indent=2, ensure_ascii=False))

    return response.json()

# res = request_perturbation_info(params={})
# print(json.dumps(res, indent=2, ensure_ascii=False))

# Identifiant Navitia de la ligne RER A
LINE_ID = "line:IDFM:C01742"

url = (
    "https://prim.iledefrance-mobilites.fr"
    "/marketplace/v2/navitia/line_reports/lines/"
    + LINE_ID.replace(":", "%3A")
    + "/line_reports"
)

headers = {
    "apikey": API_KEY,
    "Accept": "application/json"
}

params = {
    "count": 100
}

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=15
)

print("Code HTTP :", response.status_code)

response.raise_for_status()

data = response.json()

# Afficher la réponse complète pour examiner sa structure
print(json.dumps(data, indent=4, ensure_ascii=False))

with open('src/data/output_payload.json', 'w', encoding="utf-8") as f:
    f.write(json.dumps(response.json(), indent=2, ensure_ascii=False))
