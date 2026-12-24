import os
import requests

product_id = "-8eFGE7p3QETl6r0f0ekwg=="
url = f"https://api.gumroad.com/v2/products/{product_id}/files"
token = os.environ["GUMROAD_ACCESS_TOKEN"]

files = {
    'file': open('autogemini_kit.zip', 'rb')
}

data = {
    "access_token": token
}

response = requests.post(url, data=data, files=files)
print(response.status_code)
print(response.text)
