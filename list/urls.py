from django.urls import path

from list.views import index

app_name = "list"

urlpatterns = [
    path("", index, name="index")
]
