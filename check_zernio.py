import requests
import os

token = os.environ["ZERNIO_API_KEY"]
url = "https://zernio.com/api/v1/accounts"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)
print(response.json())
