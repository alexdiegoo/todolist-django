from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_tarefas, name='home'),
    path('concluir/<int:tarefa_id>/', views.concluir_tarefa, name='concluir'),
    path('deletar/<int:tarefa_id>/', views.deletar_tarefa, name='deletar'),
]