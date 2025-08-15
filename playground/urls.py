from django.urls import path
from . import views

# ULR config
urlpatterns = [
    path('hello/', views.say_hello)
]
