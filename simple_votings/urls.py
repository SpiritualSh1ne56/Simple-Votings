from django.contrib import admin
from django.urls import path

from main import views
from django.contrib.auth import views as auth_views

urlpatterns = [

    path('vote/<int:poll_id>/', views.poll_vote_view, name='poll_vote'),
    path('admin/', admin.site.urls),
    path('', views.index_page, name='index'),
    path('registration/', views.registration_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('votes_page/', views.votes_page, name='votes'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('vote/<int:poll_id>/results/', views.poll_results_view, name='poll_results'),
    path("make_votes_page/", views.make_votes_page, name="make_votes_page"),
    path("votes_page/", views.votes_page, name="votes_page"),
]
