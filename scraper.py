import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

def scrape_page(page_number):
    url = BASE_URL.format(page_number)
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.select(".product_pod")

    results = []

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        link = book.h3.a["href"]

        results.append({
            "title": title,
            "price": price,
            "link": link
        })

    return results

def scrape_multiple_pages(pages=3):
    all_data = []

    for page in range(1, pages + 1):
        print(f"Scraping page {page}...")
        data = scrape_page(page)
        all_data.extend(data)
        time.sleep(1)  # polite scraping

    return all_data

def save_to_csv(data, filename="books.csv"):
    if not data:
        print("No data to save.")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print(f"Data saved to {filename}")

if __name__ == "__main__":
    pages = int(input("How many pages to scrape? "))
    scraped_data = scrape_multiple_pages(pages)
    save_to_csv(scraped_data)
