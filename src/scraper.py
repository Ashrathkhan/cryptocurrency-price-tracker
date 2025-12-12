import os
import time
import pandas as pd
from datetime import datetime, timezone

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def get_driver():
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-debugging-port=9222")

    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def scrape_top10():
    driver = get_driver()
    driver.get("https://coinmarketcap.com/")
    wait = WebDriverWait(driver, 30)

    wait.until(EC.presence_of_element_located((By.XPATH, "//table/tbody")))
    time.sleep(5)

    rows = driver.find_elements(By.XPATH, "//table/tbody/tr")[:10]

    data = []

    for i, row in enumerate(rows, start=1):
        try:
            symbol = row.find_element(By.XPATH, ".//p[contains(@class,'coin-item-symbol')]").text
            fullname = row.find_element(By.XPATH, ".//p[contains(@class,'coin-item-name')]").text
            price = row.find_element(By.XPATH, ".//td[4]").text
            change_24h = row.find_element(By.XPATH, ".//td[5]").text
            marketcap = row.find_element(By.XPATH, ".//td[7]").text

            data.append({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "rank": i,
                "name": fullname,
                "symbol": symbol,
                "price_usd": price,
                "change_24h": change_24h,
                "market_cap": marketcap
            })

        except Exception as e:
            print("Row skip:", e)

    driver.quit()
    return pd.DataFrame(data)


def save_csv(df, path="data/top10.csv"):
    os.makedirs("data", exist_ok=True)
    header = not os.path.exists(path)
    df.to_csv(path, index=False, mode="a", header=header)


if __name__ == "__main__":
    df = scrape_top10()
    save_csv(df)
    print("✔ Saved", len(df), "rows")
