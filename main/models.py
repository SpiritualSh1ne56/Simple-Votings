from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bio = models.CharField(max_length=2000)

class Votes(models.Model):
    title=models.CharField(max_length=128, default="Пусто")
    dt=models.DateTimeField(auto_now_add=True)
    description=models.CharField(max_length=512, default="Пусто")
    votes_for = models.IntegerField(default=0)
    votes_against = models.IntegerField(default=0)