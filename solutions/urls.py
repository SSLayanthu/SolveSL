from django.urls import path
from . import views


urlpatterns = [
    path('', views.solution_list, name='solution_list'),
    path('new/<int:challenge_id>/', views.solution_create, name='solution_create'),
    path('vote/<int:solution_id>/', views.solution_vote, name='solution_vote'),
]


