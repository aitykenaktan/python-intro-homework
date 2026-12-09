import os
import requests

def fetch_data(url, api_key):
    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Oops! Could not connect to the API.")
        return None


api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("API key is missing.")
else:
    url = "https://api.restcountries.com/countries/v5?limit=100"
    data = fetch_data(url, api_key)

    if data:
        print("API connected successfully!")