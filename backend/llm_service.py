import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def analyze_invoice(invoice_text):

    prompt = f"""
Analyze this invoice.

Return ONLY valid JSON.

{{
  "risk_score": 0,
  "amount_at_risk": 0,
  "anomalies": [
    {{
      "severity": "",
      "issue": "",
      "reason": ""
    }}
  ]
}}

Invoice:
{invoice_text}
"""

    response = model.generate_content(prompt)

    text = response.text

    print("GEMINI RESPONSE:")
    print(text)

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)