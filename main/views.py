from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.handlers.wsgi import WSGIRequest
from django.shortcuts import render, redirect
from django.utils import timezone
from main.models import Votes, Profile
from django.db import models
from django.shortcuts import render, redirect
from .models import Poll, Choice, Variants
def votes_page(request):
    polls = Poll.objects.all().order_by("-created_at")
    return render(request, "votes_page.html", {"polls": polls})

def index_page(request: WSGIRequest):
    context = {
        'pagename': "Главная"
    }
    return render(request, 'pages/index.html', context)


def votes_page(request: WSGIRequest):
    context = {
        'pagename': "Список голосований"
    }
    #soft_obj=Votes(title="Тестовое голосование", description="Это голосование сделано для проверки работососоности кода")
    #soft_obj.save()
    all_obj=Votes.objects.all()
    context['votes']=all_obj
    return render(request, 'pages/votes2.html', context)


def login_page(request: WSGIRequest):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            messages.error(request, "Неверное имя пользователя или пароль.")

    return render(request, 'registration/login.html')


def registration_page(request: WSGIRequest):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password1')
        password_repeat = request.POST.get('password2')

        if password != password_repeat:
            messages.error(request, "Пароли не совпадают.")
            return redirect('/register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Это имя пользователя уже занято.")
            return redirect('/register')

        user = User.objects.create_user(username=username, password=password)
        profile = Profile(user=user)
        profile.save()
        messages.success(request, "Вы успешно зарегистрировались. Теперь вы можете войти в систему.")
        return redirect('/login')

    return render(request, 'registration/register.html')


def vote_1(request, vote_id):
    try:
        obj = Votes.objects.get(id=vote_id)
    except Votes.DoesNotExist:
        return render(request, '404.html')  # Ошибка, если голосование не найдено

    if request.method == 'POST':
        selected_choice = request.POST.get('answer')

        if request.user.is_authenticated:
            user = request.user

        if selected_choice == "red":
            obj.votes_for += 1
            soft_obj = Variants(name=obj.title, user=user, vote=obj)
            soft_obj.save()
        elif selected_choice == "blue":
            obj.votes_against += 1
            soft_obj = Variants(name=obj.title, user=user, vote=obj)
            soft_obj.save()
        obj.save()
        return redirect('http://127.0.0.1:8000/vote_1_results/', vote_id=vote_id)

    return render(request, 'pages/vote_1.html', {'vote': obj})


@login_required
def vote_1_results_page(request):
    request.user
    votes = Votes.objects.all()
    return render(request, 'pages/vote_1_results.html', { 'votes': votes })



def make_votes(request):
    if request.method == 'POST':
        selected_chocice = request.POST.get('answer')
        obj = Votes.objects.get(id=1)
        if selected_chocice == "red":
            obj.votes_for += 1
        if selected_chocice == "blue":
            obj.votes_against += 1
        obj.save()
    return render(request, 'pages/make_votes.html')




def make_votes_page(request):
    if request.method == "POST":
        question = request.POST.get("question", "").strip()
        selection_type = request.POST.get("selection_type", "single")
        raw_options = request.POST.getlist("options[]")

        # Убираем пустые строки
        options = [opt.strip() for opt in raw_options if opt.strip()]

        if not question:
            error = "Введите тему опроса."
        elif len(options) < 2:
            error = "Должно быть минимум два варианта ответа."
        else:
            error = None

        if error:
            # Вернём форму с ошибкой и уже введёнными данными
            context = {
                "error_message": error,
                "question_value": question,
                "options_values": options,
                "selection_type_value": selection_type,
            }
            return render(request, "pages/make_votes_page.html", context)

        # Создаём опрос
        poll = Poll.objects.create(
            question=question,
            allow_multiple=(selection_type == "multiple"),
        )
        # Создаём варианты
        for text in options:
            Choice.objects.create(poll=poll, text=text)

        # После сохранения можно отправить на страницу со списком опросов
        return redirect("votes_page")  # имя URL см. ниже

    # GET-запрос — просто показать пустую форму
    return render(request, "pages/make_votes_page.html")
