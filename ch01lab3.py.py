from web_crawling import get_html, check_robot

url = 'https://news.naver.com/'

name = input("섹션을 입력하세요: ")
if name == "정치":
    a_url = f'{url}section/100'
elif name == "경제":
    a_url = f'{url}section/101'
elif name == "사회":
    a_url = f'{url}section/102'
elif name == "생활/문화":
    a_url = f'{url}section/103'
elif name == "IT/과학":
    a_url = f'{url}section/105'
elif name == "세계":
    a_url = f'{url}section/104'

check_robot(url)
html = get_html(a_url)

block = html.find('ul', class_="sa_list")
head = block.find_all('li')

filename = '01.html'
file = open(filename, 'w')

for quote in head:
    title = quote.find('div', class_='sa_text')
    news = quote.find('div', class_='sa_text_press')
    link = title.a['href']
    #print(link)
    file.write(f'<a href={link}>{title.a.strong.text}</a><br>')

file.close()
