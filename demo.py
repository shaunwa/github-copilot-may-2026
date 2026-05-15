import requests
from bs4 import BeautifulSoup

class WebScraper:
    def __init__(self):
        self.soup = None
    
    def load(self, url):
        """Load a webpage from the given URL"""
        response = requests.get(url)
        self.soup = BeautifulSoup(response.text, 'html.parser')
        return self
    
    def select(self, selector):
        """Select elements using a CSS selector"""
        if self.soup is None:
            raise ValueError("No page loaded. Call load() first.")
        return self.soup.select(selector)
    
    def extract_text(self, selector):
        """Extract text from elements matching the selector"""
        elements = self.select(selector)
        return [el.text for el in elements]
    
    def search_text(self, selector, keyword):
        """Search for text containing a keyword"""
        texts = self.extract_text(selector)
        return [text for text in texts if keyword.lower() in text.lower()]

# Usage
scraper = WebScraper()
scraper.load('https://news.ycombinator.com/')
titles = scraper.extract_text('span.titleline > a')

print("Top Hacker News Titles:")
for title in titles:
    print(title)