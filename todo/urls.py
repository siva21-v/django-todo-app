from django.urls import path
from . import views

app_name = 'todo'

urlpatterns = [
    path('', views.index, name='index'),
    path('complete/<int:pk>/', views.mark_complete, name='mark_complete'),
    path('pending/<int:pk>/', views.mark_pending, name='mark_pending'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
    path('edit/<int:pk>/', views.edit_task, name='edit_task'),
]
