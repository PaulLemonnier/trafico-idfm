import requests

HOST = "https://api.open-meteo.com/"
BASE_URL = "v1/forecast"

def request_api_meteo(params: dict[str,str]) -> dict:
    """Request the IDFM API with the selected lines"""

    response = requests.get(HOST + BASE_URL, params=params, timeout=20)

    # print("URL called :", response.url)
    # print("HTTP status code:", response.status_code)

    # INFO: Insert data inside file
    # with open('src/data/output_payload.json', 'w', encoding="utf-8") as f:
    #     f.write(json.dumps(response.json(), indent=2, ensure_ascii=False))

    return response.json()
