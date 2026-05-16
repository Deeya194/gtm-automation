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

    response = requests.post(
        url,
        json=payload
    )

    data = response.json()

    if "candidates" not in data:

        return "Unable to generate response"

    return data["candidates"][0]["content"]["parts"][0]["text"]


# -----------------------------------
# AI Cold Email Generation
# -----------------------------------

def generate_email(
    company,
    segment,
    use_case,
    description,
    contact_name,
    title
):

    # -----------------------------------
    # SMB Email
    # -----------------------------------

    if segment == "SMB":

        return f"""
Hi {contact_name},

I came across {company} and noticed your work in the {description} space.

Fast-moving SMB engineering teams often need reliable developer infrastructure without adding operational complexity.

Our platform helps teams accelerate onboarding and simplify real-time API integration for use cases like {use_case.lower()}.

Would love to share how similar startups are improving developer activation.

Best,
AI GTM Team
"""

    # -----------------------------------
    # Enterprise Email
    # -----------------------------------

    return f"""
Hi {contact_name},

I was researching {company} and noticed your scale within the {description} industry.

Enterprise engineering teams often face challenges around scalability, infrastructure reliability, and developer experience for initiatives related to {use_case.lower()}.

Our platform helps organizations simplify real-time infrastructure while supporting large-scale engineering operations.

Would you be open to a short discussion next week?

Best,
AI GTM Team
"""


# -----------------------------------
# LinkedIn DM
# -----------------------------------

def generate_linkedin_dm(
    company,
    segment,
    use_case,
    contact_name,
    title
):

    if segment == "SMB":

        return f"""
Hi {contact_name},

Saw that {company} is growing in the {use_case.lower()} space.

Thought it would be interesting to connect since many SMB teams are looking for faster developer onboarding and simpler infrastructure tooling.
"""

    return f"""
Hi {contact_name},

I noticed {company} is operating at enterprise scale around {use_case.lower()} initiatives.

Would love to connect and exchange thoughts around scalable developer infrastructure.
"""