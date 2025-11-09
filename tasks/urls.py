from django.urls import path
from . import views

urlpatterns = [
    # Cuando el usuario visite la URL base (ej: "/"), llama a la función task_list
    path('', views.task_list, name='task_list'),
    path('add/', views.add_task_view, name='add_task'),
    path('complete/<int:task_id>/', views.complete_task_view, name='complete_task'), 
    path('delete/<int:task_id>/', views.delete_task_view, name='delete_task'),
]