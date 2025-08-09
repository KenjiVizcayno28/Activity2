from django.shortcuts import render

def tweets(request):
    return render(request, 'tweets.html')
def register(request):
    return render(request, 'auth/register.html')