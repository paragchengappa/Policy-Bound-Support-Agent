import json
from google import genai
from google.genai import types

client=genai.Client(api_key="YOUR_GEMINI_API_KEY_HERE")

system_rules="""
You are a customer service data extractor at a retail store.
Extract details from customer's message and return ONLY valid JSON for these exact keys:
"intent":string("refund","exchange","order_status", or"other")
"order_id":string or null
"days_ago":strong or null
"is_sale_item":boolean
"needs_human":boolean (true if customer sounds angry, asks for manager or information given isn't confidently clear)

"""

messy_caller_text="yaar I ordered a jacket 9 days ago on your clearance sale, size is too small, can i get my money back? order number is ORD-402"

response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=messy_caller_text,
    config=types.GenerateContentConfig(
        system_instruction=system_rules,
        response_mime_type="application/json",
        temperature=0.0
    )
)

parsed_data=json.loads(response.text)
print("Clean Structured Output: ")
print(json.dumps(parsed_data, indent=2))