from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='homepage'),
    path('blogs/', views.all_blogs, name='all_blogs'),
    path('stories/', views.all_stories, name='all_stories'),
    path('story/<int:pk>/', views.story_detail, name='story_detail'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
    path('phrases/', views.phrases_page, name='phrases_page'),
    
    # API endpoints for seamless UI interaction
    path('api/update-status/<str:item_type>/<int:pk>/', views.update_status, name='update_status'),
    path('api/phrase/', views.phrase_api, name='phrase_create'),
    path('api/phrase/<int:pk>/', views.phrase_api, name='phrase_detail'),
]
