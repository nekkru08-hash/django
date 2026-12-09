from django.shortcuts import render
from django.http import HttpResponse
from .models import Player,Match

def home(request):
    return render(request, 'home.html')

def team(request):
    starters = Player.objects.filter(is_starter = True).order_by('number')
    subs = Player.objects.filter(is_starter = False).order_by('number')
    context = {
        'starters':starters,
        'subs':subs,
    }
    return render (request, 'team.html',context)

def static(request):
    matches = Match.objects.all()

    wins = 0
    draws = 0
    loses = 0
    goals_for = 0
    goals_agents = 0

    for i in matches:
        goals_for+=i.our_goals
        goals_agents+=i.their_goals
        if i.our_goals > i.their_goals:
            wins+=1
        elif i.our_goals < i.their_goals:
            loses+=1
        else:
            draws+=1

    point = wins*3+draws*1

    context = {
        'matches':matches,
        'wins':wins,
        'draws':draws,
        'loses':loses,
        'goals_for':goals_for,
        'goals_agents':goals_agents,
        'point':point,
    }
    return render (request, 'static.html', context)



def about(request):
    return render(request, 'about.html')