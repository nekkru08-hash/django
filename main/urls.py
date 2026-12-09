from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.home, name='home'),
    path('team/',views.team,name='team'),
    path('stats/',views.static, name='stats'),
    path('about/',views.about, name='about'),
]

