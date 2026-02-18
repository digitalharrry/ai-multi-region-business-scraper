import time
import json
import os
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from scraper.driver_setup import get_driver


FAILED_LOG_PATH = "output/failed_urls.json"


def log_failure(detail_url, error_message):
    failure_entry = {
        "detail_url": detail_url,
        "error": error_message
    }

    # Create file if not exists
    if not os.path.exists(FAILED_LOG_PATH):
        with open(FAILED_LOG_PATH, "w", encoding="utf-8") as f:
            json.dump([], f)

    # Append failure
    with open(FAILED_LOG_PATH, "r+", encoding="utf-8") as f:
        data = json.load(f)
        data.append(failure_entry)
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()


def extract_business_details(detail_url, headless=True, retries=2):
    attempt = 0

    while attempt <= retries:
        driver = get_driver(headless=headless)

        try:
            driver.get(detail_url)

            wait = WebDriverWait(driver, 15)
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))

            data = {
                "name": None,
                "address": None,
                "phone": None,
                "rating": None,
                "detail_url": detail_url
            }

            # Name
            try:
                data["name"] = driver.find_element(By.TAG_NAME, "h1").text.strip()
            except:
                pass

            # Address
            try:
                address_element = driver.find_element(By.TAG_NAME, "address")
                data["address"] = address_element.text.strip()
            except:
                pass

            # Phone
            try:
                phone_element = driver.find_element(By.XPATH, "//a[contains(@href,'tel:')]")
                data["phone"] = phone_element.text.strip()
            except:
                pass

            # Rating
            try:
                rating_element = driver.find_element(
                    By.XPATH,
                    "//div[contains(@class,'vendbox_rateavg')]"
                )
                rating_text = rating_element.text.strip()
                if rating_text.replace('.', '', 1).isdigit():
                    data["rating"] = rating_text
            except:
                pass

            driver.quit()
            return data

        except TimeoutException:
            error_msg = f"Timeout (attempt {attempt+1})"
            print(f"{error_msg} → {detail_url}")
            driver.quit()
            attempt += 1
            time.sleep(3)

        except Exception as e:
            error_msg = str(e)
            print(f"Error extracting → {detail_url}")
            log_failure(detail_url, error_msg)
            driver.quit()
            return {
                "name": None,
                "address": None,
                "phone": None,
                "rating": None,
                "detail_url": detail_url
            }

    # If all retries fail
    log_failure(detail_url, "Max retries exceeded")

    print(f"Skipping after retries → {detail_url}")

    return {
        "name": None,
        "address": None,
        "phone": None,
        "rating": None,
        "detail_url": detail_url
    }
