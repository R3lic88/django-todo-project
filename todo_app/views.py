from django.shortcuts import render
from .models import TodoItem

def index(request):
    todo_items = todo_items.objects.all()
    return render(request, 'todo_app/index.html', {'todo_items': todo_items})
# Create your views here.
