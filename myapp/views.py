from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Show all tasks
def todo_list(request):
    tasks = Task.objects.all().order_by('completed', '-created_at')
    return render(request, 'todo_list.html', {'tasks': tasks})

# Add a new task
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Task.objects.create(title=title)
    return redirect('todo_list')

# Mark a task as done / not done
def complete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.completed = not task.completed  # toggle
    task.save()
    return redirect('todo_list')

# Delete a task
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('todo_list')
