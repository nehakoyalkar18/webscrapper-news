import requests
from bs4 import BeautifulSoup

# URL to scrape
URL = "https://www.bbc.com/news"

# Send HTTP GET request
try:
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Extract all h2 headlines
        headlines = soup.find_all('h2')

        with open("headlines.txt", "w", encoding='utf-8') as f:
            for headline in headlines:
                title = headline.get_text(strip=True)
                if title:
                    f.write(title + "\n")

        print("✅ Headlines saved to 'headlines.txt'")
    else:
        print("Failed to retrieve page. Status code:", response.status_code)

except Exception as e:
    print("Error occurred:", e)
