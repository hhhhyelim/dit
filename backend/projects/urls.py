from django.urls import path

from . import views

app_name = 'projects'

urlpatterns = [
    path('saved/', views.saved_project_list_create, name='saved-project-list-create'),
    path('saved/<int:saved_project_pk>/', views.saved_project_delete, name='saved-project-delete'),
]
