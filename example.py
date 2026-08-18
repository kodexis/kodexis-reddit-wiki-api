import requests

API_URL = "https://api.kodexis.com/Reddit-wiki"

response = requests.get(API_URL)

response.raise_for_status()

data = response.json()

print(data)
