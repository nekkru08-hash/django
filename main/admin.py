from django.contrib import admin
from .models import Player,Match

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['name','age','goals','is_starter','position','number']
    search_fields = ['name']

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['rival', 'our_goals','their_goals','date']
    search_fields = ['rival']
