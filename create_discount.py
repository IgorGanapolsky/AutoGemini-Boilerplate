import requests

url = "https://api.gumroad.com/v2/products/-8eFGE7p3QETl6r0f0ekwg==/offers"
token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"

data = {
    "access_token": token,
    "name": "EARLYBIRD",
    "amount_off": 4700 # $47 off, making it $50
}

response = requests.post(url, data=data)
print(response.json())
