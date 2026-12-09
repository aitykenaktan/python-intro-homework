import os
import requests

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("API key is missing.")
    exit()

url = "https://api.restcountries.com/countries/v5"
headers = {"Authorization": f"Bearer {api_key}"}

all_countries = []
offset = 0
more = True

try:
    while more:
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

        if response.status_code != 200:
            print("API error:", response.status_code)
            exit()

        data = response.json()["data"]

        all_countries.extend(data["objects"])
        more = data["meta"]["more"]
        offset += 100

except (requests.exceptions.RequestException, ValueError, KeyError) as error:
    print("Could not load country data:", error)
    exit()

countries = []

for item in all_countries:
    capitals = item.get("capitals") or []
    capital = capitals[0].get("name", "N/A") if capitals else "N/A"

    countries.append({
        "name": item.get("names", {}).get("common", "N/A"),
        "capital": capital,
        "region": item.get("region", "N/A"),
        "population": item.get("population", 0)
    })

while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        search = input("Search: ").strip().lower()
        matches = [c for c in countries if search in c["name"].lower()]

    elif choice == "2":
        region = input("Region: ").strip().lower()
        matches = sorted(
            [c for c in countries if c["region"].lower() == region],
            key=lambda c: c["population"],
            reverse=True
        )

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
        continue

    if not matches:
        print("No countries found.")
    else:
        for country in matches:
            print(
                f'{country["name"]} — '
                f'Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )