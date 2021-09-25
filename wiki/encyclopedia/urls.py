from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:entry>", views.entry, name="entry"),    # Path for Entry Page.
    path("search", views.search, name="search"),            # Path for Search.
    path("newEntry", views.newEntry, name="newEntry"),      # Path for New Entry Page.
    path("wiki/<str:entry>/edit", views.edit, name="edit"), # Path for Edit Entry Page.
    path("random", views.random, name="random")             # Path for Random Page.
]