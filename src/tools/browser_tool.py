import requests
from bs4 import BeautifulSoup

class BrowserTool:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def search(self, query: str, site: str = None) -> list:
        # Search for information on a specific site or general
        if site:
            url = f"https://{site}/search?q={query}"
        else:
            url = f"https://www.google.com/search?q={query}"
        
        try:
            response = self.session.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            results = []
            
            for item in soup.find_all('div', class_='search-result'):
                title = item.find('h3')
                link = item.find('a')
                if title and link:
                    results.append({
                        'title': title.text,
                        'url': link['href']
                    })
            
            return results
        except Exception as e:
            print(f"Browser search error: {e}")
            return []

    def fetch_page(self, url: str) -> str:
        # Fetch and return page content
        try:
            response = self.session.get(url)
            return response.text
        except Exception as e:
            print(f"Page fetch error: {e}")
            return ""