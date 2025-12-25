from django.urls import path
from .views import (
    TaskListView, TaskDetailView,
    TaskCreateView, TaskEditView, TaskDeleteView
)

urlpatterns = [
    path('', TaskListView.as_view(), name='task_list'),
    path('task/add/', TaskCreateView.as_view(), name='task_add'),
    path('task/<slug:slug>/', TaskDetailView.as_view(), name='task_detail'),
    path('task/<slug:slug>/edit/', TaskEditView.as_view(), name='task_edit'),
    path('task/<slug:slug>/delete/', TaskDeleteView.as_view(), name='task_delete'),
]
