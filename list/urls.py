from django.urls import path

from list.views import (
    index,
    change_complete_button,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
    TagsListView,
    TagCreateView,
    TagUpdateView,
    TagDeleteView,
)

app_name = "list"

urlpatterns = [
    path("", index, name="index"),
    path("create/", TaskCreateView.as_view(), name="task_form"),
    path("<int:pk>/update/", TaskUpdateView.as_view(), name="task_form"),
    path("<int:pk>/delete/", TaskDeleteView.as_view(), name="confirm_delete"),
    path("tags/", TagsListView.as_view(), name="tags"),
    path("tags/create/", TagCreateView.as_view(), name="tag_form"),
    path("tags/<int:pk>/update/", TagUpdateView.as_view(), name="tag_form"),
    path(
        "tags/<int:pk>/delete/",
        TagDeleteView.as_view(),
        name="tag_confirm_delete"
    ),
    path(
        "<int:pk>/change/",
        change_complete_button,
        name="change_complete_button"
    )
]
