from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bio = models.CharField(max_length=2000)

class Votes(models.Model):
    MODES = [
        ("single", "Один из многих"),
        ("multiple", "Многие ко многим"),
    ]
    title = models.CharField(max_length=128, default="Пусто")
    description = models.CharField(max_length=512, default="Пусто")
    created = models.DateTimeField(auto_now_add=True)
    mode = models.CharField(max_length=10, choices=MODES, default="single")

    def __str__(self):
        return self.title

class Variant(models.Model):
    vote = models.ForeignKey(Votes, on_delete=models.CASCADE)
    title = models.CharField(max_length=128, default="Пусто")

class UserVote(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    variant = models.ForeignKey(Variant, on_delete=models.CASCADE)
