from django.contrib import admin 
from django.urls import path 
from django.shortcuts import render 
def home_view(request): 
 
    # This 'context' dictionary is the bridge to our HTML 
 
    context = { 
 
        'site_name': 'my clothes store', 
 
        'chef_name': 'kgomotso', 
 
        'headline': 'love of food', 
 
        'food_count': 45 
 
    } 
 
    return render(request, 'index.html', context) 
 
# THE URLS (The Map) 
urlpatterns =[ 
path('admin/', admin.site.urls), 
path('', home_view), 
]