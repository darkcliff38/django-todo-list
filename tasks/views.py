from django.shortcuts import render, redirect, get_object_or_404
from .models import Task # Importamos el modelo Tarea

# Definimos la vista para mostrar la lista de tareas
def task_list(request):
    # Trae TODAS las tareas de la base de datos, ordenadas por fecha de creación
    tasks = Task.objects.all().order_by('created_date')
    
    # Prepara los datos para enviarlos a la plantilla
    context = {
        'tasks': tasks,
        'page_title': 'Mi Lista de Tareas con Django',
    }
    # Renderiza (combina) la plantilla HTML con los datos
    return render(request, 'tasks/task_list.html', context)

def add_task_view(request):
    # Verificamos si la solicitud es un POST (viene de un formulario)
    if request.method == 'POST':
        # Capturamos el dato enviado desde el formulario
        new_title = request.POST.get('task_title')
        
        # 1. Creamos el objeto (equivalente a tu antiguo task = {})
        # 2. Guardamos el objeto en la base de datos
        if new_title:
            Task.objects.create(title=new_title)

        return redirect('task_list')

def complete_task_view(request, task_id):
    # 1. Busca la tarea por su ID. Si no existe, muestra un error 404.
    task = get_object_or_404(Task, id=task_id)
    
    # 2. Lógica: Invierte el estado actual de la tarea
    task.completed = not task.completed
    
    # 3. Guarda el cambio en la base de datos
    task.save()
    
      
    # Redirigimos al usuario de vuelta a la lista principal
    return redirect('task_list')

def delete_task_view(request, task_id):
    # 1. Busca la tarea por su ID. Si no existe, error 404.
    task = get_object_or_404(Task, id=task_id)
    
    # 2. Lógica: Elimina el objeto de la base de datos
    task.delete()
    
    # 3. Redirige al usuario de vuelta a la lista principal
    return redirect('task_list')

