from django.core.management.base import BaseCommand
from config.models import Blog # Replace main_project with your actual folder name

import requests
import bs4, os, time, re
import urllib.parse

home_url = 'https://www.banglachotikahinii.com/page/{}/'

def get_total_pages():
    page_num = 1
    res = requests.get(home_url.format(page_num))
    soup = bs4.BeautifulSoup(res.text, 'html.parser')
    return int(soup.select('a.page-numbers')[-2].text.replace('Page', ''))

def get_story_metadata(inside_article):
  story_metadata = {
    'href': inside_article.select('h2.entry-title a')[0].get('href'),
    'title': inside_article.select('h2.entry-title a')[0].text.strip(),
    'category': inside_article.select('.cat-links a')[0].text.strip(),
    'tags': ', '.join(list(map(lambda tag_elem: tag_elem.text.strip(), inside_article.select('.tags-links a'))))
  }
  return story_metadata


def get_story_content(story_url):
    # story_url = urllib.parse.unquote(story_url)
    print(story_url)
    res = requests.get(story_url)
    soup = bs4.BeautifulSoup(res.text, 'html.parser')
    title = soup.select('h1.entry-title')[0].text
    content = soup.select('div.entry-content')[0].__str__()
    return title, content


class Command(BaseCommand):
    help = 'Webscrapes blogs into the database'

    def handle(self, *args, **options):
        self.stdout.write("Starting blog scraper placeholder...")
        
        total_pages = get_total_pages()
        print(f"Total Pages {total_pages}")
        for page_num in range(1, total_pages+1):
        # for page_num in range(1, 4+1):
            page_url = home_url.format(page_num)
            res = requests.get(page_url)
            soup = bs4.BeautifulSoup(res.text, 'html.parser')
            inside_articles = soup.select('.inside-article')
            print(f"Starting {page_num}...")
            for inside_article in inside_articles:
                # story_metadatas.append(get_story_metadata(inside_article))
                temp_data = get_story_metadata(inside_article)
                print(temp_data)
                title, content = get_story_content(temp_data.get('href'))
                data = {
                    'title' : temp_data.get('title'),
                    'link'  : temp_data.get('href'),
                    'text'  : content
                }
                Blog.objects.get_or_create(link=data['link'], defaults=data)
            
            print(f"{page_num}/{total_pages} done...")

        

        # sample_blogs = [
        #     {"title": "Scraped Blog 1", "text": "<p>This is content for scraped blog 1.</p>", "link": "https://example.com/blog1"},
        #     {"title": "Scraped Blog 2", "text": "<p>This is content for scraped blog 2.</p>", "link": "https://example.com/blog2"},
        # ]
        
        # for data in sample_blogs:
        #     Blog.objects.get_or_create(link=data['link'], defaults=data)
            
        self.stdout.write(self.style.SUCCESS("Successfully processed blogs script!"))
