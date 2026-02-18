import json
import os
from scraper.detail_extractor import extract_business_details


FAILED_LOG_PATH = "output/failed_urls.json"
RECOVERED_PATH = "output/recovered_data.json"


def retry_failed(headless=True):
    if not os.path.exists(FAILED_LOG_PATH):
        print("No failure log found.")
        return

    with open(FAILED_LOG_PATH, "r", encoding="utf-8") as f:
        failed_data = json.load(f)

    if not failed_data:
        print("No failed URLs to retry.")
        return

    recovered = []

    print(f"\nRetrying {len(failed_data)} failed URLs...\n")

    for entry in failed_data:
        url = entry["detail_url"]
        print(f"Retrying → {url}")

        result = extract_business_details(url, headless=headless)

        if result["name"] is not None:
            recovered.append(result)

    # Save recovered results
    with open(RECOVERED_PATH, "w", encoding="utf-8") as f:
        json.dump(recovered, f, indent=4)

    print(f"\nRecovered {len(recovered)} records.")
