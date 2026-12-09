import requests

url = "https://thisurldoesnotexist.example.com"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Request was successful!")
    else:
        print("Oops! Server returned an error:", response.status_code)

except requests.exceptions.RequestException:
    print("Oops! Couldn't connect to the server. Please try again.")