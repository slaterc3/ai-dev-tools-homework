from django.shortcuts import render, get_object_or_404, redirect
from .models import Todo


def todo_list(request):
    """Display list of all todos"""
    todos = Todo.objects.all()
    return render(request, 'todo/todo_list.html', {'todos': todos})


def todo_detail(request, pk):
    """Display detail of a specific todo"""
    todo = get_object_or_404(Todo, pk=pk)
    return render(request, 'todo/todo_detail.html', {'todo': todo})


def todo_create(request):
    """Create a new todo"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        Todo.objects.create(title=title, description=description)
        return redirect('todo:todo_list')
    return render(request, 'todo/todo_form.html')


def todo_update(request, pk):
    """Update an existing todo"""
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.title = request.POST.get('title', todo.title)
        todo.description = request.POST.get('description', todo.description)
        todo.completed = 'completed' in request.POST
        todo.save()
        return redirect('todo:todo_detail', pk=todo.pk)
    return render(request, 'todo/todo_form.html', {'todo': todo})


def todo_delete(request, pk):
    """Delete a todo"""
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
        return redirect('todo:todo_list')
    return render(request, 'todo/todo_confirm_delete.html', {'todo': todo})
