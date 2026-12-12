import requests

webhook_url="YOUR_WEBHOOK_URL_HERE"

post_call_data={
    "call_id":"CALL-9082",
    "customer_name":"Parag",
    "intent":"return_request",
    "eligible_for_refund":False,
    "reason":"Item bought on final sale",
    "needs_human_followup":True
}

try:
    response=requests.post(webhook_url, json=post_call_data,timeout=5)
    print("Webhook Status Code: ",response.status_code)
except requests.exceptions.RequestException as e:
    print("Request failed: ",e)