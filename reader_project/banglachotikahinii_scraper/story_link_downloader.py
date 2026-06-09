import requests
import bs4, os, time, re, json
import pandas as pd

home_url = 'https://www.banglachotikahinii.com/page/{}/'
page_num = 1
headers = {
    "Accept": "*/*",
    "Accept-Encoding": "gzip, deflate",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "sec-ch-ua": '"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0"
}
res = requests.get(home_url.format(page_num), headers=headers)
if res.status_code==200:
  print('Banglachoitkahinii responding')
else:
  print('Not responding', res.status_code)
soup = bs4.BeautifulSoup(res.text, 'html.parser')

def get_total_pages(soup):
  return int(soup.select('a.page-numbers')[-2].text.replace('Page', ''))

def get_story_metadata(inside_article):
  story_metadata = {
    'href': inside_article.select('h2.entry-title a')[0].get('href'),
    'title': inside_article.select('h2.entry-title a')[0].text.strip(),
    'category': inside_article.select('.cat-links a')[0].text.strip(),
    'tags': ', '.join(list(map(lambda tag_elem: tag_elem.text.strip(), inside_article.select('.tags-links a'))))
  }
  return story_metadata

page_num = 1
page_url = home_url.format(page_num)
res = requests.get(page_url)
soup = bs4.BeautifulSoup(res.text, 'html.parser')

total_pages = get_total_pages(soup)
print(f"Total Pages {total_pages}")
story_metadatas = []
# for page_num in range(1, total_pages+1):
for page_num in range(1, 4+1):
  page_url = home_url.format(page_num)
  res = requests.get(page_url)
  soup = bs4.BeautifulSoup(res.text, 'html.parser')
  inside_articles = soup.select('.inside-article')
  print(f"Starting {page_num}...")
  for inside_article in inside_articles:
    story_metadatas.append(get_story_metadata(inside_article))
  print(f"{page_num}/{total_pages} done...")


with open('banglachotikahinii_scraper/story_links.json', 'w', encoding='utf8') as f:
    f.write(json.dumps(story_metadatas, ensure_ascii=False))