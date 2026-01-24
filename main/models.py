from django.contrib.auth.models import User
from django.db import models






class Poll(models.Model):
    question = models.CharField('Тема опроса', max_length=255)
    allow_multiple = models.BooleanField(
        'Разрешить несколько вариантов',
        default=False,
    )
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    def __str__(self):
        return self.question


class Choice(models.Model):
    poll = models.ForeignKey(
        Poll,
        related_name='choices',
        on_delete=models.CASCADE,
    )
    text = models.CharField('Текст варианта', max_length=255)
    votes = models.PositiveIntegerField('Количество голосов', default=0)

    def __str__(self): 
        return self.text
class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bio = models.CharField(max_length=2000)

class Votes(models.Model):
    title=models.CharField(max_length=128, default="Пусто")
    dt=models.DateTimeField(auto_now_add=True)
    description=models.CharField(max_length=512, default="Пусто")
    votes_for = models.IntegerField(default=0)
    votes_against = models.IntegerField(default=0)

class Variants(models.Model):
    name = models.CharField(max_length=100)
    vote = models.ForeignKey(Votes, on_delete=models.CASCADE, default=1)
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)