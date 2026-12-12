# POLICY BOUND SERVICE AGENT

TThis is a policy-bound support agent that extracts key information from customer messages, evaluates deterministic system rules for decision-making, and returns valid JSON as a post-call receipt

## Tech Stack & Libraries
**Language:** Python 3
**Libraries:** `google-genai` (Gemini API), `requests` (HTTP/Webhooks), `json`

## 4-STEP FLOW:
1. Messy Caller Input
2. LLM JSON Extraction
3. Policy Guardrails
4. Post-Call Webhook Receipt

## How to Run
```bash
pip install requests google-genai
python3 step5_mini_agent.py
