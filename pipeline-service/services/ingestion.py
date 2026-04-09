import requests

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all_data():
    page = 1
    limit = 10
    all_data = []

    while True:
        res = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        data = res.json()

        records = data["data"]

        if not records:
            break

        all_data.extend(records)

        if len(records) < limit:
            break

        page += 1

    return all_data