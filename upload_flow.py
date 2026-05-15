import requests
import os

token = "DrgUp1gQHhWGcgcNnb_npOzjE69EVfli4sNm63aWtx4"
file_name = "autogemini_kit.zip"
file_size = 7112

# Step 1: Request Presigned URL
url = "https://api.gumroad.com/v2/files/upload"
headers = {
    "Authorization": f"Bearer {token}"
}
data = {
    "file_name": file_name,
    "file_size": file_size
}

response = requests.post(url, headers=headers, json=data)
print("Step 1 Response:", response.json())

if response.json().get('success'):
    upload_data = response.json()
    file_id = upload_data['file_id']
    upload_url = upload_data['upload_url']
    fields = upload_data['fields']

    # Step 2: Upload to S3
    files = {'file': open(file_name, 'rb')}
    s3_response = requests.post(upload_url, data=fields, files=files)
    print("Step 2 Status:", s3_response.status_code)

    # Step 3: Complete Upload
    complete_url = "https://api.gumroad.com/v2/files/complete"
    complete_data = {
        "file_id": file_id
    }
    complete_response = requests.post(complete_url, headers=headers, json=complete_data)
    print("Step 3 Response:", complete_response.json())

    if complete_response.json().get('success'):
        file_url = complete_response.json()['file_url']
        print("File URL:", file_url)
        
        # Step 4: Attach to Product
        product_id = "-8eFGE7p3QETl6r0f0ekwg=="
        product_url = f"https://api.gumroad.com/v2/products/{product_id}"
        product_data = {
            "files": [
                {
                    "url": file_url,
                    "name": "AutoGemini Developer Kit"
                }
            ]
        }
        # Note: Gumroad API PUT /v2/products/:id might expect form data or JSON
        # Let's try JSON first
        final_response = requests.put(product_url, headers=headers, json=product_data)
        print("Step 4 Response:", final_response.json())
