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
from django.shortcuts import render, get_object_or_404, redirect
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
        'pagename': "Список голосований",
        'polls': Poll.objects.all().prefetch_related('choices')  # Оптимизация запросов
    }
    return render(request, 'pages/votes2.html', context)


def poll_vote_view(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)

    if request.method == 'POST':
        selected_choices = request.POST.getlist('choice')

        if not selected_choices:
            messages.error(request, 'Пожалуйста, выберите хотя бы один вариант.')
            return redirect('poll_vote', poll_id=poll_id)

        if not poll.allow_multiple and len(selected_choices) > 1:
            messages.error(request, 'Можно выбрать только один вариант.')
            return redirect('poll_vote', poll_id=poll_id)

        for choice_id in selected_choices:
            try:
                choice = Choice.objects.get(pk=choice_id, poll=poll)
                choice.votes += 1
                choice.save()
            except Choice.DoesNotExist:
                messages.error(request, f'Некорректный вариант голосования (ID: {choice_id})')
                return redirect('poll_vote', poll_id=poll_id)

        messages.success(request, 'Ваш голос успешно учтён!')
        return redirect('votes_page')

    return render(request, 'pages/poll_vote.html', {
        'poll': poll,
        'choices': poll.choices.all(),
    })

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


def poll_results_view(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)
    choices = poll.choices.all().order_by('-votes')
    total_votes = sum(choice.votes for choice in choices)

    choices_data = []
    colors = ['#28a745', '#17a2b8', '#ffc107', '#dc3545', '#6f42c1', '#fd7e14']

    for idx, choice in enumerate(choices):
        percent = round((choice.votes / total_votes * 100), 1) if total_votes > 0 else 0
        choices_data.append({
            'text': choice.text,
            'votes': choice.votes,
            'percent': percent,
            'color': colors[idx % len(colors)]
        })

    return render(request, 'pages/poll_results.html', {
        'poll': poll,
        'total_votes': total_votes,
        'choices_data': choices_data,
        'allow_multiple': poll.allow_multiple,
    })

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

def make_votes_page(request):
    if request.method == "POST":
        question = request.POST.get("question", "").strip()
        selection_type = request.POST.get("selection_type", "single")
        raw_options = request.POST.getlist("options[]")

        options = [opt.strip() for opt in raw_options if opt.strip()]

        if not question:
            error = "Введите тему опроса."
        elif len(options) < 2:
            error = "Должно быть минимум два варианта ответа."
        else:
            error = None

        if error:
            context = {
                "error_message": error,
                "question_value": question,
                "options_values": options,
                "selection_type_value": selection_type,
            }
            return render(request, "pages/make_votes_page.html", context)

        poll = Poll.objects.create(
            question=question,
            allow_multiple=(selection_type == "multiple"),
        )
        for text in options:
            Choice.objects.create(poll=poll, text=text)

        return redirect("votes_page")

    return render(request, "pages/make_votes_page.html")
