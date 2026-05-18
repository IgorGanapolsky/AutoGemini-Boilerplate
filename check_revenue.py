import requests
import json

token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"
url = "https://api.gumroad.com/v2/sales"
params = {
    "access_token": token,
    "product_id": "-8eFGE7p3QETl6r0f0ekwg=="
}

response = requests.get(url, params=params)
data = response.json()

if data.get('success'):
    sales = data.get('sales', [])
    total_revenue = sum(sale['net_revenue'] for sale in sales) / 100.0 # Convert cents to dollars
    print(f"Total Sales: {len(sales)}")
    print(f"Total Net Revenue: ${total_revenue:.2f}")
else:
    print("Failed to fetch sales data.")
    print(data)
