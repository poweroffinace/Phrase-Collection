
import urllib.parse, requests, bs4

url = 'https://www.banglachotikahinii.com/bangla-students-sex-story/bangla-panu-golpo-%E0%A6%85%E0%A6%AC%E0%A6%BF%E0%A6%AC%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4-%E0%A6%95%E0%A6%9A%E0%A6%BF-%E0%A6%AC%E0%A7%8C/'
encoded_str = url
decoded_str = urllib.parse.unquote(encoded_str)

print(decoded_str) 



def get_story_content(story_url):
  res = requests.get(story_url)
  soup = bs4.BeautifulSoup(res.text, 'html.parser')
  title = soup.select('h1.entry-title')[0].text
  content = soup.select('div.entry-content')[0].__str__()
  return title, content


title, content = get_story_content(decoded_str)

print(title)