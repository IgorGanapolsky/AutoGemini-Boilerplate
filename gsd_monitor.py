import requests
import json
import time

token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"
product_id = "-8eFGE7p3QETl6r0f0ekwg=="

def monitor_sales():
    print("RALPH LOOP: Starting 24/7 Revenue Monitor...")
    last_count = 0
    
    # In a real 24/7 script, this would loop. For CLI, we run once and report.
    url = f"https://api.gumroad.com/v2/sales"
    params = {"access_token": token, "product_id": product_id}
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if data.get('success'):
            sales = data.get('sales', [])
            current_count = len(sales)
            total_revenue = sum(sale['net_revenue'] for sale in sales) / 100.0
            
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Sales: {current_count} | Revenue: ${total_revenue:.2f}")
            
            if current_count > last_count:
                print("🚨 NEW SALE DETECTED! GSD PROTOCOL SUCCESSFUL. 🚨")
        else:
            print("Revenue monitor failed to fetch data.")
    except Exception as e:
        print(f"Monitor error: {e}")

if __name__ == "__main__":
    monitor_sales()
