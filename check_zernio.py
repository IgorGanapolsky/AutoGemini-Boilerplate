import requests
import os

token = "sk_9c8ff426e81bf557b6413721f62b12e13083ef1069a35a9a6ef694889695483b"
url = "https://zernio.com/api/v1/accounts"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)
print(response.json())
