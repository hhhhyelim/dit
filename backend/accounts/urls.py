from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup),
    path('check-email/', views.check_email),
    path('check-nickname/', views.check_nickname),
    path('login/', views.login),
    path('logout/', views.logout),
    path('me/', views.me),
    # path('mypage/', views.mypage),
]