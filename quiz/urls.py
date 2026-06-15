from django.urls import path
from .views import home, leaderboard

urlpatterns = [
    path('', home, name='home'),
    path('leaderboard/', leaderboard, name='leaderboard'),
]