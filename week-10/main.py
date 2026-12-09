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


def parse_countries(data):
    countries = []

    for item in data.get("data", {}).get("objects", []):
        capitals = item.get("capitals") or []

        capital = capitals[0].get("name", "N/A") if capitals else "N/A"

        countries.append({
            "name": item.get("names", {}).get("common", "N/A"),
            "capital": capital,
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0)
        })

    return countries


def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("API key is missing.")
        return

    url = (
        "https://api.restcountries.com/countries/v5"
        "?response_fields=names.common,capitals,region,population&limit=100"
    )

    data = fetch_data(url, api_key)

    if data:
        countries = parse_countries(data)
        print(f"Successfully loaded {len(countries)} countries!")

        for country in countries[:5]:
            print(country["name"])


if __name__ == "__main__":
    main()