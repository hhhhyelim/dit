from django.urls import path
from .views import (
    DbtiTypeListView, DbtiTypeDetailView, DbtiQuestionListView, 
    DbtiResultCreateView, DbtiResultDetailView, DbtiLatestResultView
)

app_name = 'dbti'

urlpatterns = [
    path('types/', DbtiTypeListView.as_view(), name='type-list'),
    path('types/<str:code>/', DbtiTypeDetailView.as_view(), name='type-detail'),

    path('questions/', DbtiQuestionListView.as_view(), name='question-list'),
    
    path('results/', DbtiResultCreateView.as_view(), name='result-create'),
    path('results/latest/', DbtiLatestResultView.as_view(), name='result-latest'),
    path('results/<int:result_id>/', DbtiResultDetailView.as_view(), name='result-detail'),
]