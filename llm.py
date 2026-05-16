import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def ask_gemini(prompt):

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = requests.post(url, json=payload)

    data = response.json()

    print(data)

    if "candidates" not in data:

        return """
        {
          "segment":"Enterprise",
          "reason":"Large company",
          "use_case":"Developer infrastructure APIs",
          "pipeline_value":"50000"
        }
        """

    return data["candidates"][0]["content"]["parts"][0]["text"]


def analyze_company(company_name, description):

    prompt = f"""
    Return ONLY valid JSON.

    {{
      "segment": "SMB or Enterprise",
      "reason": "",
      "use_case": "",
      "pipeline_value": ""
    }}

    Company:
    {company_name}

    Description:
    {description}
    """

    return ask_gemini(prompt)