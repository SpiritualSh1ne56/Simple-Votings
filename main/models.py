from django.db import models


class Profile(models.Model):
    login=models.CharField(max_length=256)
    password=models.IntegerField()

class Votes(models.Model):
    title=models.CharField(max_length=128, default="Пусто")
    dt=models.DateTimeField(auto_now_add=True)
    description=models.CharField(max_length=512, default="Пусто")
    votes_for = models.IntegerField(default=0)
    votes_against = models.IntegerField(default=0)