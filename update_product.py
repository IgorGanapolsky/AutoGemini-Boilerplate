import requests

product_id = "-8eFGE7p3QETl6r0f0ekwg=="
url = f"https://api.gumroad.com/v2/products/{product_id}"
token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"

with open("GUMROAD_KIT.md", "r") as f:
    description = f.read()

data = {
    "access_token": token,
    "name": "Automotive AI Masterclass: Build Android Auto Apps with Gemini",
    "price": 9700,
    "description": description,
    "custom_permalink": "automotive-ai-masterclass"
}

response = requests.put(url, data=data)
print(response.json())
