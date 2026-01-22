from django.urls import path
from .views import *

urlpatterns = [
    path('', video_game, name="video/game"),
]
