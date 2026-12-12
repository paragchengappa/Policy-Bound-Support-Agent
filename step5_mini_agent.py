import json
import requests
from google import genai
from google.genai import types

GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE"
WEBHOOK_URL="YOUR_WEBHOOK_URL_HERE"

client=genai.Client(api_key=GEMINI_API_KEY)

MOCK_ORDERS={
    "ORD-402":{"customer":"Parag","item":"Winter Jacket","is_sale_item":True,"day_since_delivery":9},
    "ORD-505":{"customer":"Riya","item":"Running Shoes","is_sale_item":False,"day_since_delivery":3},
    "ORD-780":{"customer":"Rohan","item":"Yoga Mat","is_sale_item":"False","day_since_delivery":7}
}

def run_support_workflow(caller_message):
    print(f"\nCaller says: {caller_message}")

    system_rules="""
    Extract details from the customer's message and return ONLY valid JSON:
    "intent":string("refund","exchange", or "other")
    "order_id":string or null
    "wants_manager":boolean
    """

    res=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=caller_message,
        config=types.GenerateContentConfig(
            system_instruction=system_rules,
            response_mime_type="application/json",
            temperature=0.0
        ))

    extracted=json.loads(res.text)
    order_id=extracted.get("order_id")

    order=MOCK_ORDERS.get(order_id)

    if extracted.get("wants_manager"):
        decision,reason,handoff="ESCALTE","Caller requested manager",True      #how does this line work, how are decision, reason and handoff considered keywords and dont show error?
    elif not order:
        decision, reason, handoff="ESCALATE",f"Order{order_id} not found in system",False
    elif order.get("is_sale_item"):
        decision, reason, handoff="DENIED_EXCHANGE_ONLY",f"Order {order_id} is a sale item, hence cannot be refunded", False
    elif int(order.get("days_since_delivery",99))>7:                           
        decision, reason, handoff="DENIED_WINDOW_EXPIRED",f"Order {order_id} has passed the return/exchange window", False
    else:
        decision, reason,handoff="APPROVED","Eligible for full refund", False

    post_call_receipt={
        "order_id":order_id,
        "intent":extracted.get("intent"),
        "decision":decision,
        "reason":reason,
        "needs_human_followup":handoff
    }
    print("Post-Call Decision: ",json.dumps(post_call_receipt, indent=2))

    if WEBHOOK_URL.startswith("http"):
        hook_res=requests.post(WEBHOOK_URL, json=post_call_receipt, timeout=5)
        print("Webhook Delivered! Status: ", hook_res.status_code)

run_support_workflow("yarr I ordered a jacket 9 days ago, size is too tight, refund chahiye. order ORD-402")
run_support_workflow("Hi, I want to return my running shoes, order ORD-505, they don't fit")
