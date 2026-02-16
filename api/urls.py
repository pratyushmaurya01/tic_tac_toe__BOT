from django.urls import path
from api import views

urlpatterns = [
    path("", views.home, name="home"),
    path("normal/human/", views.normal_human, name="normal_human"),
    path("normal/bot/", views.normal_bot, name="normal_bot"),
    path("vanishing/human/", views.vanishing_human, name="vanishing_human"),
    path("vanishing/bot/", views.vanishing_bot, name="vanishing_bot"),
]

