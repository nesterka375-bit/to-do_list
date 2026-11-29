from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views import generic

from list.forms import TaskForm, TagForm
from list.models import Task, Tag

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


class TagsListView(generic.ListView):
    model = Tag
    template_name = "list/tags.html"


class TagCreateView(generic.CreateView):
    model = Tag
    form_class = TagForm
    template_name = "list/tag_form.html"
    success_url = reverse_lazy("list:tags")


class TagUpdateView(generic.UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "list/tag_form.html"
    success_url = reverse_lazy("list:tags")


class TagDeleteView(generic.DeleteView):
    model = Tag
    template_name = "list/tag_confirm_delete.html"
    success_url = reverse_lazy("list:tags")