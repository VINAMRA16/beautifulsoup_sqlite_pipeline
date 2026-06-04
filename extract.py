import requests
from bs4 import BeautifulSoup
import config

def scrape_live_books():
    """Extracts live HTML data from the target URL and parses it."""
    print(f"📡 Connecting to live target: {config.TARGET_URL}")
    
    try:
        
        response = requests.get(config.TARGET_URL, timeout=10)
        response.raise_for_status() # The Alarm System
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        books_html = soup.find_all('article', class_='product_pod')
        
        extracted_data = []
        
        for book in books_html:
            
            title = book.h3.a['title']
            
            price = book.find('p', class_='price_color').text
            
            extracted_data.append({"title": title, "price": price})
            
        print(f"✅ Successfully ripped {len(extracted_data)} records from the live HTML.")
        return extracted_data

    except requests.exceptions.RequestException as e:
        print(f"❌ Extraction failed: {e}")
        return None

