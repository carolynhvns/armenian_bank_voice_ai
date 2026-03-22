import requests
from bs4 import BeautifulSoup
import os

# Բանկերի էջերի հղումները
BANKS_DATA = {
    "ameria": {
        "credits": "https://ameriabank.am/personal/loans",
        "deposits": "https://ameriabank.am/personal/saving/deposits/ameria-deposit",
        "branches": "https://ameriabank.am/service-network"
    },
    "vtb": {
        "credits": "https://www.vtb.am/am/credits",
        "deposits": "https://www.vtb.am/am/deposit#deposit-1",
        "branches": "https://www.vtb.am/am/map"
    },
    "fastbank": {
        "credits": "https://www.fastbank.am/hy/individual/loans",
        "deposits": "https://www.fastbank.am/hy/individual/deposits",
        "branches": "https://www.fastbank.am/hy/branches"
    }
}

def scrape_bank_pages():
    raw_dir = "data/raw/"
    if not os.path.exists(raw_dir):
        os.makedirs(raw_dir)

    headers = {'User-Agent': 'Mozilla/5.0'}

    for bank_name, categories in BANKS_DATA.items():
        file_path = os.path.join(raw_dir, f"{bank_name}.txt")
        print(f"Scraping {bank_name}...")
        
        with open(file_path, "w", encoding="utf-8") as f:
            for category, url in categories.items():
                try:
                    response = requests.get(url, headers=headers, timeout=10)
                    if response.status_code == 200:
                        soup = BeautifulSoup(response.content, 'html.parser')
                        
                        text = soup.get_text(separator='\n', strip=True)
                        
                        
                        f.write(f"---{category.capitalize()}---\n")
                        f.write(text)
                        f.write("\n\n")
                except Exception as e:
                    print(f"Error scraping {url}: {e}")

if __name__ == "__main__":
    scrape_bank_pages()