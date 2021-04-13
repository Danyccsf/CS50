from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:entry>", views.entry, name="entry"),    # Path for Entry page. It calls the views.entry method.
    path("newEntry", views.newEntry, name="newEntry"),      # New entry
    path("wiki/<str:entry>/edit", views.edit, name="edit"), # Edit entry
    path("random", views.random, name="random"),            # Random page
    path("search", views.search, name="search")             # Search
]