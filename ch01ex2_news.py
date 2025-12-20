import requests
from bs4 import BeautifulSoup

def get_html(url):
    try:
        resp = requests.get(url, timeout = 10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, 'html.parser')
        return soup
    except requests.exceptions.RequestException as e:
        print('requests failed:', e)
        return None

def check_robot(url):
    robots_url = f'{url}/robots.txt'
    try:
        resp = requests.get(robots_url, timeout = 10)
        resp.raise_for_status()
        print(resp.text)
    except requests.exceptions.RequestException as e:
        print('request failed:', e)

url = 'https://news.naver.com/'

check_robot(url)
it_url = f'{url}section/105'
html = get_html(it_url)

block = html.find('ul', class_="sa_list")
head = block.find_all('li')

for quote in head:
    title = quote.find('div', class_="sa_text")
    news = quote.find('div', class_="sa_text_press")
    link = title.a
    print(title.text, news, link['href'])
    #print(quote)