import pandas as pd
import json
import time
from google import genai


def enrich_with_gemini(input_csv, output_csv, api_key, limit=20):
    """
    Enrich scraped restaurant data using Gemini LLM.
    Only processes `limit` rows to stay within free-tier limits.
    """

    client = genai.Client(api_key=api_key)

    df = pd.read_csv(input_csv)

    # Limit enrichment to avoid free-tier rate issues
    df_to_enrich = df.head(limit)

    enriched_rows = []

    for index, row in df_to_enrich.iterrows():
        print(f"Enriching {index+1}/{len(df_to_enrich)} → {row['name']}")

        prompt = f"""
You are a structured data enrichment engine.

Classify the restaurant below into STRICT JSON format.

Restaurant Details:
Name: {row['name']}
Address: {row['address']}
Rating: {row['rating']}

Return ONLY valid JSON with no explanation:

{{
    "cuisine_type": "",
    "restaurant_category": "",
    "price_tier": "Low/Medium/Premium",
    "likely_customer_type": ""
}}
"""

        try:
            response = client.models.generate_content(
                model="gemini-1.0-pro",
                contents=prompt,
            )

            content = response.text.strip()

            # Clean markdown formatting if present
            content = content.replace("```json", "").replace("```", "").strip()

            structured_data = json.loads(content)

            # Basic schema safety check
            for field in [
                "cuisine_type",
                "restaurant_category",
                "price_tier",
                "likely_customer_type",
            ]:
                if field not in structured_data:
                    structured_data[field] = None

        except Exception as e:
            print("Gemini error:", e)

            structured_data = {
                "cuisine_type": None,
                "restaurant_category": None,
                "price_tier": None,
                "likely_customer_type": None,
            }

        combined = {**row.to_dict(), **structured_data}
        enriched_rows.append(combined)

        # Prevent rate-limit issues
        time.sleep(2)

    enriched_df = pd.DataFrame(enriched_rows)
    enriched_df.to_csv(output_csv, index=False)

    print(f"Gemini enrichment completed for {len(enriched_rows)} records.")
