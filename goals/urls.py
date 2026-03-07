from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardView.as_view()),
    path('goals/', views.GoalListCreateView.as_view()),
    path('goals/<int:pk>/', views.GoalDetailView.as_view()),
    path('tasks/<int:pk>/toggle/', views.TaskToggleView.as_view()),
]