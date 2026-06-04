import config 
from extract import scrape_live_books
from transform import clean_data
from load import load_to_db

def run_live_pipeline():
    print("🚀 IGNITION: Starting Live Web Scraper ETL...\n")
    
    raw_html_data = scrape_live_books()
    clean_df = clean_data(raw_html_data)
    load_to_db(clean_df)
    
    print("\n🏁 SUCCESS: Live Data Pipeline Complete.")

if __name__ == "__main__":
    run_live_pipeline()