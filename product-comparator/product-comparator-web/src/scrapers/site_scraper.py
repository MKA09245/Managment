import requests
from bs4 import BeautifulSoup

class SiteScraper:
    def __init__(self, url):
        self.url = url

    def fetch_page(self):
        response = requests.get(self.url)
        if response.status_code == 200:
            return response.text
        else:
            raise Exception(f"Failed to fetch page: {self.url}")

    def parse_products(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        products = []

        # Example parsing logic (this will need to be customized based on the actual HTML structure)
        for product_div in soup.find_all('div', class_='product'):
            article = product_div.find('span', class_='article').text
            name = product_div.find('h2', class_='name').text
            model = product_div.find('span', class_='model').text
            products.append({
                'article': article,
                'name': name,
                'model': model
            })

        return products

    def scrape(self):
        html = self.fetch_page()
        return self.parse_products(html)