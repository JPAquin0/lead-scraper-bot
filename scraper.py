import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

URLS = [
    'https://books.toscrape.com/catalogue/category/books_1/index.html',
    'http://books.toscrape.com/',
]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

all_products = []

for URL in URLS:
    print(f"\nScraping URL: {URL}")
    try:
        response = requests.get(URL, headers=HEADERS)
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to fetch {URL}: {e}")
        continue

    soup = BeautifulSoup(response.content, 'html.parser')
    cards = soup.find_all('article', class_='product_pod')
    print(f"Found {len(cards)} product cards on {URL}")

    for card in cards:
        try:
            name_tag = card.find('h3').find('a')
            name = name_tag['title'].strip() if name_tag else 'N/A'

            price_tag = card.find('p', class_='price_color')
            price = price_tag.text.strip() if price_tag else 'N/A'

            rating_tag = card.find('p', class_='star-rating')
            rating = ' '.join(rating_tag['class']) if rating_tag else 'N/A'

            all_products.append({
                'Source URL': URL,
                'Product Name': name,
                'Price': price,
                'Rating Class': rating
            })
            print(f"Added: {name} | {price} | {rating}")
        except Exception as e:
            print(f"Error processing product card: {e}")
            continue

    time.sleep(1)

if all_products:
    df = pd.DataFrame(all_products)
    df.to_excel('products_books_examples.xlsx', index=False)
    print(f"\nDone! {len(all_products)} products saved to 'products_books_examples.xlsx'")
else:
    print("\nNo products extracted from any URL.")

