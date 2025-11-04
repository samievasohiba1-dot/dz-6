from django.shortcuts import render
from .models import Settings

def home(request):
    settings = Settings.objects.first()
    return render(request, 'index.html', {'settings': settings})


