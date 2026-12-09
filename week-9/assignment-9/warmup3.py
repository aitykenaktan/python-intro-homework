import os
import requests

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    print("API key is missing.")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

headers = {"Authorization": f"Bearer {api_key}"}

response = requests.get(url, headers=headers)
data = response.json()

countries = data["data"]["objects"]

for country in countries[:10]:
    print(country["names"]["common"])