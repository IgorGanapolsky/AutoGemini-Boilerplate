import os
import requests

url = "https://api.gumroad.com/v2/products"
token = os.environ["GUMROAD_ACCESS_TOKEN"]

with open("GUMROAD_KIT.md", "r") as f:
    description = f.read()

data = {
    "access_token": token,
    "name": "Automotive AI Masterclass: Build Android Auto Apps with Gemini",
    "price": 9700,
    "description": description,
    "custom_permalink": "automotive-ai-masterclass-kit"
}

response = requests.post(url, data=data)
print(response.json())
