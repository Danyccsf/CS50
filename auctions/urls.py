from django.urls import path

from django.conf.urls.static import static
from django.conf import settings

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    # paths added for each model to the project
    path("createlisting", views.createlisting, name="createlisting"),
    path("auctionlisting/<int:auctionlisting_id>", views.activelisting, name="auctionlisting"),
    path("watchlist", views.watchlist, name="watchlist"),
    path("category", views.category, name="category"),
    path("createcategory", views.createcategory, name="createcategory"),
    path("category/<int:specific_id>", views.specific, name="specific"),
    path("comment/<int:auctionlisting_id>", views.comment, name="comment") 
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)