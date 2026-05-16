import streamlit as st
import pandas as pd
import json
import time

from apollo import search_companies, get_contacts
from llm import analyze_company
from outreach import generate_email, generate_linkedin_dm
from segmentation import segment_company


# -----------------------------------
# Streamlit Config
# -----------------------------------

st.set_page_config(
    page_title="AI GTM Automation Workflow",
    layout="wide"
)

st.title("AI GTM Automation Workflow")

st.write(
    "AI-powered outbound SDR workflow for SMB and Enterprise accounts"
)


# -----------------------------------
# Main Workflow
# -----------------------------------

if st.button("Run Workflow"):

    companies = search_companies()

    rows = []

    progress = st.progress(0)

    total_companies = len(companies)

    # -----------------------------------
    # Process Each Company
    # -----------------------------------

    for index, company in enumerate(companies):

        try:

            # -----------------------------------
            # Company Data
            # -----------------------------------

            name = company.get(
                "name",
                "Unknown Company"
            )

            description = company.get(
                "industry",
                "Technology"
            )

            domain = company.get(
                "primary_domain",
                ""
            )

            employees = company.get(
                "estimated_num_employees",
                0
            )

            st.write(f"Processing: {name}")

            # -----------------------------------
            # Rule-Based Segmentation
            # -----------------------------------

            rule_segment = segment_company(
                employees
            )

            # -----------------------------------
            # AI Company Analysis
            # -----------------------------------

            analysis = analyze_company(
                name,
                description
            )

            # Gemini may return dict OR JSON string

            if isinstance(analysis, dict):

                analysis_json = analysis

            else:

                cleaned = (
                    analysis
                    .replace("```json", "")
                    .replace("```", "")
                    .strip()
                )

                analysis_json = json.loads(
                    cleaned
                )

            # -----------------------------------
            # Extract AI Insights
            # -----------------------------------

            use_case = analysis_json.get(
                "use_case",
                "Developer infrastructure APIs"
            )

            pipeline_value = analysis_json.get(
                "pipeline_value",
                "$50,000"
            )

            # -----------------------------------
            # Contact Discovery
            # -----------------------------------

            contacts = get_contacts(domain)

            # Fallback Contacts

            if not contacts:

                contacts = [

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

            # -----------------------------------
            # Generate Outreach ONCE per Company
            # -----------------------------------

            email = generate_email(
                company=name,
                segment=rule_segment,
                use_case=use_case,
                description=description,
                contact_name="Engineering Team",
                title="Engineering Team"
            )

            linkedin_dm = generate_linkedin_dm(
                company=name,
                segment=rule_segment,
                use_case=use_case,
                contact_name="Engineering Team",
                title="Engineering Team"
            )

            # Prevent Gemini Rate Limits

            time.sleep(2)

            # -----------------------------------
            # Add Contact Rows
            # -----------------------------------

            for contact in contacts:

                person_name = contact.get(
                    "name",
                    "Unknown"
                )

                title = contact.get(
                    "title",
                    "Unknown Role"
                )

                rows.append({

                    "Company": name,

                    "Contact": person_name,

                    "Title": title,

                    "Employees": employees,

                    "Segment": rule_segment,

                    "Industry": description,

                    "Use Case": use_case,

                    "Pipeline Value": pipeline_value,

                    "Cold Email": email,

                    "LinkedIn DM": linkedin_dm
                })

            # -----------------------------------
            # Progress Bar
            # -----------------------------------

            progress.progress(
                (index + 1) / total_companies
            )

        except Exception as e:

            st.error(
                f"Error processing company {name}: {e}"
            )

    # -----------------------------------
    # Create DataFrame
    # -----------------------------------

    df = pd.DataFrame(rows)

    # -----------------------------------
    # Dashboard Table
    # -----------------------------------

    st.subheader("Generated Pipeline")

    st.dataframe(
        df,
        use_container_width=True
    )

    # -----------------------------------
    # Metrics
    # -----------------------------------

    total_accounts = len(df)

    smb_count = len(
        df[df["Segment"] == "SMB"]
    )

    enterprise_count = len(
        df[df["Segment"] == "Enterprise"]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Accounts",
        total_accounts
    )

    col2.metric(
        "SMB Accounts",
        smb_count
    )

    col3.metric(
        "Enterprise Accounts",
        enterprise_count
    )

    # -----------------------------------
    # CSV Download
    # -----------------------------------

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Pipeline CSV",
        data=csv,
        file_name="pipeline.csv",
        mime="text/csv"
    )

    st.success(
        "Workflow Completed Successfully!"
    )