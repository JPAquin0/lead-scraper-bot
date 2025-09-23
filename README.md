# 🤖 Multi-Website Scraper Bot

This project is an automation bot built with Python that performs web scraping on multiple websites to collect product or content data. The collected information (e.g., product name, price, description, rating) is automatically saved into an Excel spreadsheet.

## ✨ Features

- Accesses multiple URLs defined in the script.
- Extracts structured information such as product name, price, description, and rating (depending on the site).
- Saves all the scraped data into a single `.xlsx` file.
- Simulates a real browser with headers to reduce the chance of blocking.

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas

## 🚀 How to Run

1. Clone this repository or download the project files.  
2. Create and activate a virtual environment:  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   python scraper.py
⚠️ Notes

! The HTML structure is different for each website. You may need to adjust the CSS selectors in scraper.py to match the site you want to scrape.

! This project is for educational purposes only. Make sure you respect each website’s robots.txt and Terms of Service before scraping.

Powered by U6 DEV Store.
