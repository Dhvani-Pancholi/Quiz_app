from django.contrib import admin
from django.urls import path,include
from quiz import views

urlpatterns = [
    path('', views.home, name='home'),
    path('quiz_list/', views.quiz_list, name='quiz_list'),
    path('quiz_attempt/<int:quiz_id>/', views.quiz_attempt, name='quiz_attempt'),
    path('result/<int:submission_id>/', views.result, name='result'),
    path('events/', views.events, name='events'),
    path('quiz_attempts/', views.quiz_attempts_list, name='quiz_attempts_list'),
    path('results/', views.results_list, name='results_list'),
]