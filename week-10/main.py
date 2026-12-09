import os
import requests


def fetch_data(url, api_key, offset):
    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(
            url,
            headers=headers,
            params={
                "response_fields": "names.common,capitals,region,population",
                "limit": 100,
                "offset": offset
            },
            timeout=15
        )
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


def load_countries(url, api_key):
    countries = []
    offset = 0

    while True:
        data = fetch_data(url, api_key, offset)

        if data is None:
            return None

        countries.extend(parse_countries(data))

        if not data.get("data", {}).get("meta", {}).get("more", False):
            break

        offset += 100

    return countries


def show_countries(countries):
    if not countries:
        print("No countries found.")
        return

    for country in countries:
        print(
            f'{country["name"]} — '
            f'Capital: {country["capital"]} | '
            f'Region: {country["region"]} | '
            f'Population: {country["population"]:,}'
        )


def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("API key is missing.")
        return

    url = "https://api.restcountries.com/countries/v5"

    countries = load_countries(url, api_key)

    if countries is None:
        return

    print(f"Successfully loaded {len(countries)} countries!")

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search = input("Search: ").strip().lower()
            matches = [
                country for country in countries
                if search in country["name"].lower()
            ]
            show_countries(matches)

        elif choice == "2":
            region = input("Region: ").strip().lower()
            matches = sorted(
                [
                    country for country in countries
                    if country["region"].lower() == region
                ],
                key=lambda country: country["population"],
                reverse=True
            )
            show_countries(matches)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()