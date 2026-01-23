import requests
from bs4 import BeautifulSoup
import time

URL = "https://www.google.com"

def scrape_google_homepage():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }

        response = requests.get(URL, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.text.strip()
        print("\nGoogle Page Title:\n")
        print(title)

    except requests.exceptions.RequestException as e:
        print("Request error:", e)

    except Exception as e:
        print("Parsing error:", e)

if __name__ == "__main__":
    scrape_google_homepage()
    time.sleep(2)
