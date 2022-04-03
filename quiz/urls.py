from django.urls import path

from django.conf.urls.static import static
from django.conf import settings

from . import views   

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("quizlist/<int:quizlist_id>", views.activelist, name="quizlist"),
    path("category", views.category, name="category"),
    path("createlist", views.createlist, name="createlist"),
    path("createcategory", views.createcategory, name="createcategory"),
    path("createquestion", views.createquestion, name="createquestion"), 
    path("createanswer", views.createanswer, name="createanswer"), 
    path("category/<int:specific_id>", views.specific, name="specific"),
    path("category/<int:specific_id>/<pk>", views.quiz_view, name="quiz_view"),
    path("<pk>/", views.quiz_view, name="quiz_view"),
    path("<pk>/data/", views.quizdata_view, name="quizdata_view"),  
    path("<pk>/save/", views.savequiz_view, name="savequiz_view"),
    path("testfactory", views.testfactory, name="testfactory"),
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)