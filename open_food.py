import requests

def fetch_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"

    response = requests.get(url, timeout=5)
    if response.status_code != 200:
        return None
    data = response.json()

    if data["status"] == 0:
        return None
    return data["product"]
