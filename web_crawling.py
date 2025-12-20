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