from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time

MAX_PRODUCTS = 1500      # ← عدد الصفوف المطلوب
MAX_PAGES = 50          # ← أقصى عدد صفحات (يمكنك تقليله)

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

base_url = "https://www.sparkfun.com/audio.html?page={}"

names = []
prices = []
links = []

page = 1

while len(names) < MAX_PRODUCTS and page <= MAX_PAGES:
    url = base_url.format(page)
    print("Scraping:", url)

    driver.get(url)
    time.sleep(3)
    print(driver.page_source)

    products = driver.find_elements(By.CSS_SELECTOR, "li.product-item")

    if not products:
        break

    for product in products:
        if len(names) >= MAX_PRODUCTS:   # ← إيقاف فوري عند 1500
            break

        try:
            title = product.find_element(By.CSS_SELECTOR, "a.product-item-link")
            price = product.find_element(By.CSS_SELECTOR, ".price")

            names.append(title.text.strip())
            prices.append(price.text.strip())
            links.append(title.get_attribute("href"))

        except:
            continue

    page += 1

driver.quit()

df = pd.DataFrame({
    "name": names,
    "price": prices,
    "link": links
})

df.to_csv("sparkfun_products.csv", index=False, encoding="utf-8-sig")

print("Rows:", len(df))