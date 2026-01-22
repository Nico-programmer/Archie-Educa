from django.shortcuts import render
from .models import *

def video_game(request):
    resource = Resource.objects.all()
    return render(request, 'video_game.html', {'resources': resource})