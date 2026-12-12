import json
import requests

raw_payload='{"customer":{"name":"Parag","order_id":"ORD-101"},"items":[{"name":"Shoes","on_sale":true}]}'
data=json.loads(raw_payload)

customer_name=data.get("customer",{}).get("name","Unknown")
print(f"Customer: {customer_name}")

response=requests.get("https://dummyjson.com/carts/1",timeout=5)
print("API Status Code:",response.status_code)
print("First Product in Cart:",response.json()["products"][0]["title"])