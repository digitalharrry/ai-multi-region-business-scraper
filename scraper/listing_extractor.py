import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from scraper.driver_setup import get_driver


BASE_URL = "https://www.justdial.com"


def scroll_until_no_new_results(
    driver,
    pause_range=(2.5, 4.5),
    max_idle_rounds=8,
    max_results=100
):
    last_count = 0
    idle_rounds = 0

    while True:
        driver.execute_script("window.scrollBy(0, 600);")
        time.sleep(random.uniform(*pause_range))

        cards = driver.find_elements(By.CLASS_NAME, "resultbox")
        current_count = len(cards)

        if current_count >= max_results:
            print(f"Reached max result limit: {max_results}")
            break

        if current_count > last_count:
            print(f"Loaded {current_count} listings...")
            last_count = current_count
            idle_rounds = 0
        else:
            idle_rounds += 1

        if idle_rounds >= max_idle_rounds:
            print("No new listings after extended idle. Stopping scroll.")
            break




def extract_listings(region="Delhi", category="Restaurants", headless=True):
    url = f"{BASE_URL}/{region}/{category}"

    driver = get_driver(headless=headless)
    driver.get(url)

    wait = WebDriverWait(driver, 15)

    listings_data = []

    try:
        wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "resultbox"))
        )

        scroll_until_no_new_results(driver)

        cards = driver.find_elements(By.CLASS_NAME, "resultbox")

        for card in cards:
            try:
                anchor = card.find_element(By.CSS_SELECTOR, "h2 a")

                name = anchor.text.strip()
                detail_url = anchor.get_attribute("href")

                if not detail_url:
                    continue

                listings_data.append({
                    "name": name,
                    "detail_url": detail_url,
                    "region": region,
                    "category": category
                })

            except Exception:
                continue

    except Exception as e:
        print("Listing extraction error:", e)

    finally:
        driver.quit()

    return listings_data
