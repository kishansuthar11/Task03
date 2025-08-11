from datetime import datetime
import requests
from bs4 import BeautifulSoup

NEWS_URL = "https://www.bbc.com/news"
OUTPUT_FILE = f"headlines_{datetime.now().strftime('%Y-%m-%d')}.txt"

def fetch_html(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
        return None

def extract_headlines(html_content):
    soup = BeautifulSoup(html_content, "html.parser")
    headlines = []
    for h2_tag in soup.find_all("h2"):
        text = h2_tag.get_text(strip=True)
        if text and len(text) > 5:
            headlines.append(text)
    return headlines

def save_to_file(headlines, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Current Task: Scrape BBC News Headlines\n")
        file.write("Upcoming Task: Scrape headlines from another news source\n\n")
        for index, headline in enumerate(headlines, start=1):
            file.write(f"{index}. {headline}\n")
    print(f"✅ Headlines saved to {filename}")

def main():
    html_content = fetch_html(NEWS_URL)
    if not html_content:
        return
    headlines = extract_headlines(html_content)
    if headlines:
        save_to_file(headlines, OUTPUT_FILE)
    else:
        print("⚠ No headlines found. Try changing the tag or website.")

if __name__ == "__main__":
    main()
