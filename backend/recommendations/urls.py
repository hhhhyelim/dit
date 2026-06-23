from django.urls import path
from . import views

urlpatterns = [
    path('sessions/', views.session_list_create),
    path('sessions/<int:session_pk>/', views.session_detail),
    path('sessions/<int:session_pk>/messages/', views.message_create),
]