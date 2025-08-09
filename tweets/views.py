from msilib.schema import ListView

from django.shortcuts import render
from django.views import View

from tweets.models import Tweet


# Create your views here.
class TweetsView(ListView):
    qs = Tweet.objects.all()
    context_object_name = 'tweets'

def detail_view(request):
    obj = Tweet.objects.get(id=1)
    print(obj)
    context = {'obj': obj}
    return render(request, '', context)


