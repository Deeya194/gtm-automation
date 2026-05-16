import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("APOLLO_API_KEY")

headers = {
    "Content-Type": "application/json",
    "Cache-Control": "no-cache",
    "X-Api-Key": API_KEY
}


def search_companies():

    all_companies = []

    # -----------------------------------
    # Enterprise Search
    # -----------------------------------

    enterprise_queries = [
        "enterprise technology",
        "cloud infrastructure",
        "developer platform"
    ]

    # -----------------------------------
    # SMB / Startup Search
    # -----------------------------------

    smb_queries = [
        "saas startup",
        "developer tools startup",
        "api startup"
    ]

    queries = enterprise_queries + smb_queries

    for query in queries:

        try:

            url = "https://api.apollo.io/v1/organizations/search"

            payload = {
                "page": 1,
                "per_page": 3,
                "q_keywords": query
            }

            response = requests.post(
                url,
                json=payload,
                headers=headers
            )

            data = response.json()

            companies = data.get(
                "organizations",
                []
            )

            all_companies.extend(companies)

        except Exception as e:

            print(f"Error fetching companies: {e}")

    # -----------------------------------
    # Manual SMB Injection
    # Improves demo quality
    # -----------------------------------

    smb_demo_companies = [

        {
            "name": "Linear",
            "industry": "Software Development",
            "primary_domain": "linear.app",
            "estimated_num_employees": 200
        },

        {
            "name": "Cal.com",
            "industry": "Scheduling SaaS",
            "primary_domain": "cal.com",
            "estimated_num_employees": 50
        },

        {
            "name": "Postman",
            "industry": "API Platform",
            "primary_domain": "postman.com",
            "estimated_num_employees": 800
        }

    ]

    all_companies.extend(
        smb_demo_companies
    )

    # -----------------------------------
    # Remove duplicate companies
    # -----------------------------------

    unique_companies = []

    seen = set()

    for company in all_companies:

        name = company.get("name")

        if name not in seen:

            seen.add(name)

            unique_companies.append(company)

    # Return only first 10 companies
    return unique_companies[:10]


def get_contacts(domain):

    try:

        url = "https://api.apollo.io/v1/mixed_people/search"

        payload = {
            "q_organization_domains": [domain],

            "person_titles": [
                "Founder",
                "CTO",
                "VP Engineering",
                "Product Manager",
                "Growth Lead"
            ],

            "page": 1,
            "per_page": 4
        }

        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        data = response.json()

        people = data.get(
            "people",
            []
        )

        # fallback contacts if Apollo fails
        if not people:

            people = [
                {
                    "name": "Sample Founder",
                    "title": "Founder"
                },
                {
                    "name": "Sample CTO",
                    "title": "CTO"
                },
                {
                    "name": "Sample VP Engineering",
                    "title": "VP Engineering"
                }
            ]

        return people

    except Exception as e:

        print(f"Error fetching contacts: {e}")

        return [
            {
                "name": "Sample Founder",
                "title": "Founder"
            },
            {
                "name": "Sample CTO",
                "title": "CTO"
            }
        ]