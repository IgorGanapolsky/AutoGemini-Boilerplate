import requests

url = "https://api.gumroad.com/v2/products"
token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"

params = {
    "access_token": token
}

response = requests.get(url, params=params)
print(response.json())
