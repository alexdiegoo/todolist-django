from django.shortcuts import render,redirect

# Create your views here.
from .models import Tarefa

def list_tarefas(request):
    if request.method == 'POST':
        texto_digitado = request.POST.get('novo_titulo')

        Tarefa.objects.create(titulo=texto_digitado)

        return redirect('home')

    minhas_tarefas = Tarefa.objects.all()

    contexto = {
        'tarefas': minhas_tarefas
    }

    return render(request, 'lista.html', contexto)

def concluir_tarefa(request, tarefa_id):
    tarefa = Tarefa.objects.get(id=tarefa_id)

    tarefa.concluida = True

    tarefa.save()

    return redirect('home')

def deletar_tarefa(request, tarefa_id):
    tarefa = Tarefa.objects.get(id=tarefa_id)
    tarefa.delete()
    return redirect('home')
