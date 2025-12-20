import requests
from bs4 import BeautifulSoup

for i in range(1, 11):
    def get_html(url):
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, 'html.parser')
        return soup

    site = f"https://quotes.toscrape.com/page/{i}/"
    html = get_html(site)

    box = html.find_all('div', class_='quote')

    for quote in box:
        text = quote.find('span', class_='text')
        author = quote.find('small', class_='author')
        tags = quote.find_all('a', class_='tag')

        print(text.get_text())
        print(author.get_text())

        for t in tags:
            print(t.text, end = ' ')
        print()