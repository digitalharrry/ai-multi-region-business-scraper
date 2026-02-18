import json
import time
import os

from scraper.listing_extractor import extract_listings
from scraper.detail_extractor import extract_business_details
from processor.clean_data import clean_data
from processor.validate_data import validate_data
from processor.llm_enrichment import enrich_with_gemini
from scraper.retry_failed import retry_failed



API_KEY = os.getenv("GEMINI_API_KEY")


def main():
    print("\nSTEP 1: Extracting listings for multiple regions...\n")

    regions = ["Delhi", "Noida", "Ghaziabad"]
    all_listings = []

    for region in regions:
        print(f"\nExtracting listings for {region}...\n")

        region_listings = extract_listings(
            region=region,
            category="Restaurants",
            headless=True
        )

        print(f"Extracted {len(region_listings)} listings from {region}")

        all_listings.extend(region_listings)

    print(f"\nTotal listings extracted across regions: {len(all_listings)}\n")

    print("\nSTEP 2: Extracting detail pages...\n")

    all_data = []

    for index, listing in enumerate(all_listings):
        print(f"Processing {index+1}/{len(all_listings)} → {listing['name']}")

        details = extract_business_details(
            detail_url=listing["detail_url"],
            headless=True
        )

        combined = {
            "name": details["name"],
            "region": listing["region"],
            "category": listing["category"],
            "address": details["address"],
            "phone": details["phone"],
            "rating": details["rating"],
            "detail_url": details["detail_url"]
        }

        all_data.append(combined)

        time.sleep(2)

    # Save raw JSON
    with open("output/raw_data.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, indent=4, ensure_ascii=False)

    print("\nRaw data saved to output/raw_data.json")

    print("\nSTEP 3: Cleaning data...\n")

    clean_data(
        input_path="output/raw_data.json",
        output_path="output/cleaned_data.csv"
    )

    print("Cleaned data saved to output/cleaned_data.csv")

    print("\nSTEP 4: Validating data...\n")

    validation_results = validate_data(
        input_csv_path="output/cleaned_data.csv",
        report_path="output/validation_report.txt"
    )

    print("Validation Summary:")
    print(validation_results)

    print("\nSTEP 5: Enriching with Gemini (LLM)...\n")

    enrich_with_gemini(
        input_csv="output/cleaned_data.csv",
        output_csv="output/enriched_data.csv",
        api_key=API_KEY
    )

    print("\nPipeline completed successfully.")

    print("\nChecking for failed URLs...\n")
    retry_failed(headless=True)


if __name__ == "__main__":
    main()
