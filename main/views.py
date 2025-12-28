from django.core.handlers.wsgi import WSGIRequest
from django.shortcuts import render
from django.utils import timezone
from main.models import Votes


def index_page(request: WSGIRequest):
    context = {
        'pagename': "Главная"
    }
    return render(request, 'pages/index.html', context)


def votes_page(request: WSGIRequest):
    context = {
        'pagename': "Список голосований"
    }
    soft_obj=Votes(title="Тестовое голосование", description="Это голосование сделано для проверки работососоности кода")
    soft_obj.save()
    all_obj=Votes.objects.all()
    context['votes']=all_obj
    return render(request, 'pages/votes2.html', context)


def login_page(request: WSGIRequest):
    raise NotImplementedError


def registration_page(request: WSGIRequest):
    raise NotImplementedError
def vote_1(request):
    return render(request, 'pages/vote_1.html')