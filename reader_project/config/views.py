import random
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Story, Phrase, Blog

def homepage(request):
    current_readings = Story.objects.filter(currentReading=True)
    all_phrases = list(Phrase.objects.all())
    # Safely get up to 5 random phrases
    random_phrases = random.sample(all_phrases, min(len(all_phrases), 5))
    return render(request, 'homepage.html', {
        'current_readings': current_readings,
        'random_phrases': random_phrases
    })

def all_blogs(request):
    blogs = Blog.objects.all()
    return render(request, 'all_blogs.html', {'blogs': blogs})

def all_stories(request):
    stories = Story.objects.all()
    return render(request, 'all_stories.html', {'stories': stories})

def story_detail(request, pk):
    story = get_object_or_404(Story, pk=pk)
    return render(request, 'detail.html', {'item': story, 'type': 'story'})

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, 'detail.html', {'item': blog, 'type': 'blog'})

@csrf_exempt
def update_status(request, item_type, pk):
    if request.method == 'POST':
        data = json.loads(request.body)
        field = data.get('field')
        value = data.get('value')
        
        model = Story if item_type == 'story' else Blog
        item = get_object_or_404(model, pk=pk)
        
        if hasattr(item, field):
            setattr(item, field, value)
            item.save()
            return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=400)

@csrf_exempt
def phrase_api(request, pk=None):
    if request.method == 'POST':  # Create
        data = json.loads(request.body)
        story_id = data.get('story_id')
        story = Story.objects.filter(id=story_id).first() if story_id else None
        phrase = Phrase.objects.create(text=data.get('text', ''), story=story)
        return JsonResponse({'id': phrase.id, 'text': phrase.text})

    elif request.method == 'PUT' and pk:  # Update
        data = json.loads(request.body)
        phrase = get_object_or_404(Phrase, pk=pk)
        phrase.text = data.get('text', phrase.text)
        phrase.save()
        return JsonResponse({'id': phrase.id, 'text': phrase.text})

    elif request.method == 'DELETE' and pk:  # Delete
        phrase = get_object_or_404(Phrase, pk=pk)
        phrase.delete()
        return JsonResponse({'status': 'deleted'})

def phrases_page(request):
    phrases = Phrase.objects.all().order_by('-created_at')
    return render(request, 'phrases.html', {'phrases': phrases})
