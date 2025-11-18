from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def index(request):
    # show pending and completed tasks separately
    pending = Task.objects.filter(completed=False).order_by('-created_at')
    completed = Task.objects.filter(completed=True).order_by('-created_at')
    form = TaskForm()
    
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo:index')
    
    return render(request, 'index.html', {
        'pending': pending,
        'completed': completed,
        'form': form
    })

def mark_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = True
    task.save()
    return redirect('todo:index')

def mark_pending(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = False
    task.save()
    return redirect('todo:index')

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('todo:index')

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('todo:index')
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'edit.html', {'form': form, 'task': task})
