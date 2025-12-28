from django.core.handlers.wsgi import WSGIRequest
from django.shortcuts import render
from django.utils import timezone


def index_page(request: WSGIRequest):
    context = {
        'pagename': "Главная"
    }
    return render(request, 'pages/index.html', context)


def votes_page(request: WSGIRequest):
    raise NotImplementedError


def login_page(request: WSGIRequest):
    raise NotImplementedError


def registration_page(request: WSGIRequest):
    raise NotImplementedError
def vote_1(request):
    return render(request, 'pages/vote_1.html')