from django.urls import path
from . import views


urlpatterns = [
    path('', views.challenge_list, name='challenge_list'),
    path('<int:pk>/', views.challenge_detail, name='challenge_detail'),
    path('new/', views.challenge_create, name='challenge_create'),
]


