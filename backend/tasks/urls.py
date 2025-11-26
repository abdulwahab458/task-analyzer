from django.urls import path
from .views import AnalyzeTasksAPIView, SuggestTasksAPIView

urlpatterns = [
    path('analyze/', AnalyzeTasksAPIView.as_view()),
    path('suggest/', SuggestTasksAPIView.as_view()),
]
