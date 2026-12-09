from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    number = models.IntegerField()
    position = models.CharField(max_length=255)
    goals = models.IntegerField()
    is_starter = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} {self.number} {self.is_starter}"


class Match(models.Model):
    rival = models.CharField(max_length=255)
    date = models.DateTimeField()
    our_goals = models.IntegerField(default=0)
    their_goals = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.rival} {self.our_goals} : {self.their_goals}"