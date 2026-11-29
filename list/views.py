from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views import generic

from list.forms import TaskForm
from list.models import Task

def index(request: HttpRequest) -> HttpResponse:
    tasks = Task.objects.prefetch_related("tags").all()
    return render(request, "list/index.html", {"task_list": tasks})


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    template_name = "list/task_form.html"
    success_url = reverse_lazy("list:index")


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "list/task_form.html"
    success_url = reverse_lazy("list:index")


class TaskDeleteView(generic.DeleteView):
    model = Task
    template_name = "list/task_confirm_delete.html"
    success_url = reverse_lazy("list:index")
