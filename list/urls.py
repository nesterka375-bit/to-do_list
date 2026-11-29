from django.urls import path

from list.views import (
    index,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
)

app_name = "list"

urlpatterns = [
    path("", index, name="index"),
    path("create/", TaskCreateView.as_view(), name="create"),
    path("<int:pk>/update/", TaskUpdateView.as_view(), name="update"),
    path("<int:pk>/delete/", TaskDeleteView.as_view(), name="delete"),
]
