from django.core.management.base import BaseCommand
from config.models import Story # Replace main_project with your actual folder name
import urllib.parse, requests, bs4

def get_story_content(story_url):

    story_url = urllib.parse.unquote(story_url)
    res = requests.get(story_url)
    soup = bs4.BeautifulSoup(res.text, 'html.parser')
    title = soup.select('h1.entry-title')[0].text
    content = soup.select('div.entry-content')[0].__str__()
    return title, content

def scrape_entire_series():
    base_url = "https://www.banglachotikahinii.com/bangla-choti-group-sex/sundori-bou-ebong-teen-kamuk-boss-{}/"
    episodes = 22
    urls = [base_url.format(i) for i in range(1, episodes+1)]

    title = "ডায়েরির পাতা - সুন্দরী বউ এবং তিন কামুক বস"

    text = ""
    for url in urls:
        _title, content = get_story_content(url)
        text = text + "<br>" + content 
    
    return title, text


class Command(BaseCommand):
    help = 'Webscrapes stories into the database'

    def handle(self, *args, **options):
        self.stdout.write("Starting story scraper...")
        
        # url = 'https://www.banglachotikahinii.com/bangla-students-sex-story/bangla-panu-golpo-%E0%A6%85%E0%A6%AC%E0%A6%BF%E0%A6%AC%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4-%E0%A6%95%E0%A6%9A%E0%A6%BF-%E0%A6%AC%E0%A7%8C/'
        # title, content = get_story_content(url)
        # sample_stories = [
        #     # {"title": "Scraped Story 1", "text": "<p>Once upon a time, in a clean minimalist codebase...</p>"},
        #     # {"title": "Scraped Story 2", "text": "<p>The layout rendered fluidly across all tablets and devices.</p>"},
        #     {"title": title, "text": content},
        # ]
        
        title, content = scrape_entire_series()
        sample_stories = [
            {"title" : title, "text" : content}
        ]

        for data in sample_stories:
            Story.objects.get_or_create(title=data['title'], defaults=data)
            
        self.stdout.write(self.style.SUCCESS("Successfully processed stories script!"))
