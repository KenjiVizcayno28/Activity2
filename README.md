"""
# Django Tweet App

A simple Django application that allows users to create and view tweets.

## Quick Setup

1. Create a Django project and an app (example: `tweets`).
2. Replace the contents of the app files with the code below.
3. Create templates from the strings provided in this file.
4. Run migrations and start the server.

Requirements:
    pip install django pillow
"""

# models.py
from django.db import models

class Tweet(models.Model):
    content = models.TextField()
    image = models.ImageField(upload_to='tweets/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Tweet {self.id} - {self.content[:30]}"

# forms.py
from django import forms
from .models import Tweet

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'image']

# views.py
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from .forms import TweetForm
from .models import Tweet

def create_tweet_view(request):
    form = TweetForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('tweets_list')
    return render(request, 'tweet_form.html', {'form': form})

class TweetListView(ListView):
    model = Tweet
    template_name = 'tweet_list.html'
    context_object_name = 'tweets'

class TweetDetailView(DetailView):
    model = Tweet
    template_name = 'tweet_detail.html'
    context_object_name = 'tweet'

# urls.py
from django.urls import path
from .views import create_tweet_view, TweetListView, TweetDetailView

urlpatterns = [
    path('', TweetListView.as_view(), name='tweets_list'),
    path('tweet/<int:pk>/', TweetDetailView.as_view(), name='tweet_detail'),
    path('tweet/new/', create_tweet_view, name='create_tweet'),
]

# Template strings (save these into templates folder)

TEMPLATE_TWEET_FORM = """
<h2>Create a Tweet</h2>
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Tweet</button>
</form>
"""

TEMPLATE_TWEET_LIST = """
<h2>All Tweets</h2>
<a href="{% url 'create_tweet' %}">Create New Tweet</a>
<ul>
    {% for tweet in tweets %}
        <li>
            <a href="{% url 'tweet_detail' tweet.pk %}">{{ tweet }}</a>
            - {{ tweet.created_at }}
        </li>
    {% endfor %}
</ul>
"""

TEMPLATE_TWEET_DETAIL = """
<h2>{{ tweet }}</h2>
<p>{{ tweet.content }}</p>
{% if tweet.image %}
    <img src="{{ tweet.image.url }}" alt="Tweet Image">
{% endif %}
<p>Posted on: {{ tweet.created_at }}</p>
<a href="{% url 'tweets_list' %}">Back to list</a>
"""

"""
Save the templates above as:
- templates/tweet_form.html
- templates/tweet_list.html
- templates/tweet_detail.html
"""

# END OF FILE
