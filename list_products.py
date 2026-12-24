import os
import requests

url = "https://api.gumroad.com/v2/products"
token = os.environ["GUMROAD_ACCESS_TOKEN"]

params = {
    "access_token": token
}

response = requests.get(url, params=params)
print(response.json())
