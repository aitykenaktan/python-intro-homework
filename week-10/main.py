import os
import requests
import matplotlib.pyplot as plt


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
            "name": item.get("names", {}).get("common") or "N/A",
            "capital": capital,
            "region": item.get("region") or "N/A",
            "population": item.get("population") or 0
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


def create_population_chart(countries):
    if not countries:
        print("No data available for visualization.")
        return None

    top_countries = sorted(
        countries,
        key=lambda country: country["population"],
        reverse=True
    )[:10]

    names = [country["name"] for country in top_countries]

    populations = [
        country["population"] / 1000000
        for country in top_countries
    ]

    plt.figure(figsize=(12, 6))
    plt.bar(names, populations, color="steelblue")

    plt.title("Top 10 Countries by Population")
    plt.xlabel("Country")
    plt.ylabel("Population (millions)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "population_chart.png"
    )

    plt.savefig(output_path, dpi=300)
    plt.close()

    return output_path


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
        print("3. Create population chart")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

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
            chart_path = create_population_chart(countries)

            if chart_path:
                print(f"Chart saved to: {chart_path}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()