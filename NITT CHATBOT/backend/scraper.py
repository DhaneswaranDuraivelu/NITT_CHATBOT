import requests
from bs4 import BeautifulSoup
import os


URLS = [
"https://www.nitt.edu/",
"https://www.nitt.edu/home/academics/",
"https://www.nitt.edu/home/admissions/",
"https://www.nitt.edu/home/facilities/hostels/",
]


DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)




def scrape():

    for i, url in enumerate(URLS):
        r = requests.get(url)
        soup = BeautifulSoup(r.text, "html.parser")
        text = soup.get_text(separator=" ", strip=True)




        with open(f"{DATA_DIR}/page_{i}.txt", "w", encoding="utf-8") as f:
            f.write(text)




if __name__ == "__main__":
    scrape()
    print("Scraping completed.")