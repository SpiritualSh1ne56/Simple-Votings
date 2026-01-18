from django.contrib import admin
from django.urls import path

from main import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index_page, name='index'),
    path('registration/', views.registration_page, name='registration'),
    path('login/', views.login_page, name='login'),
    path('votes_page/', views.votes_page, name='votes'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('vote/1/', views.vote_1, name='vote_1'),
    path('make/votes/', views.make_votes, name='make_votes'),
    path("make_votes_page/", views.make_votes_page, name="make_votes_page"),
    path("votes_page/", views.votes_page, name="votes_page"),
    path("vote_1_results/", views.vote_1_results_page, name="vote_1_results"),
]
