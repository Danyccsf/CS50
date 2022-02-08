from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError

# Resonses added:
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse

from .models import User

# Models imported: 
from network.models import User, Post, Follow, Like
from django import forms
from django.db.models import OuterRef, Subquery, Count, Exists
from django.views.generic import ListView
from django.core.paginator import Paginator
import time

# Maximun number of posts per page:
MAX_PPP = 10

# Define the new post form class:
class CreatePostForm(forms.Form):
    posttext = forms.Field(widget=forms.Textarea(
        {'rows': '3', 'maxlength': 160, 'class': 'form-control', 'placeholder': "Write a post here"}), label="New Post", required=True)

# Define the new edit post form class:
class CreateEditPostForm(forms.Form):
    id_edit_text = forms.Field(widget=forms.Textarea(
        {'rows': '3', 'maxlength': 160, 'class': 'form-control', 'placeholder': "Write a post here", 'id': 'id_edit_text'}), label="New Post", required=True)

def index(request):
    # If user is logged in, get the user id, the likes and the posts of the user:
    if request.user.is_authenticated:
        user = request.session['_auth_user_id'] 
        likes = Like.objects.filter(post=OuterRef('id'), user_id=user) 
        posts = Post.objects.filter().order_by('-postdate').annotate(current_like=Count(likes.values('id')))
    else: 
        # Otherwise, get all posts:
        posts = Post.objects.order_by('-postdate').all()
    
    # Paginate the posts, get the current page number and the number of posts per page:
    paginator = Paginator(posts, MAX_PPP)           
    pagenumber = request.GET.get('page')           
    pageobj = paginator.get_page(pagenumber)  

    # Render the indexpage.html template with the posts and the paginator:
    return render(request, "network/index.html", {  
        # Pass the page object, the form and the form_edit to the template:
        'posts': pageobj,
        'form': CreatePostForm(),
        'formedit': CreateEditPostForm()
    })

def following(request):
    # If user is logged in, get the user id, the likes, the followers and the posts of the user: 
    if request.user.is_authenticated:
        user = request.session['_auth_user_id']
        followers = Follow.objects.filter(follower=user)
        likes = Like.objects.filter(post=OuterRef('id'), user_id=user)
        posts = Post.objects.filter(user_id__in=followers.values('following_id')).order_by('-postdate').annotate(current_like=Count(likes.values('id')))
    
    # Otherwise, redirect to login page:
    else:
        return HttpResponseRedirect(reverse("login")) 

    # Paginate the posts, get the current page number and the page object:
    paginator = Paginator(posts, MAX_PPP)
    pagenumber = request.GET.get('page')
    pageobj = paginator.get_page(pagenumber)

    # Render the following.html template with the posts and the new post form:
    return render(request, "network/following.html", {
        'posts': pageobj, 
        'form': CreatePostForm()
    })

def postmessage(request):

    # If request method is POST, get the form data and create a new post:
    if request.method == "POST":
        form = CreatePostForm(request.POST)

        # If form is valid, get the user id, the post text, create and save a new post to the database:
        if form.is_valid():
            user = User.objects.get(id=request.session['_auth_user_id']) 
            text = form.cleaned_data["posttext"]    
            post = Post(user=user, text=text)       
            post.save()                            

            # Redirect to the index page:
            return HttpResponseRedirect(reverse("index"))

    # Otherwise, redirect to the index page:
    else:
        return HttpResponseRedirect(reverse("index"))

def editpost(request, id):

    # If request method is POST, get the form data and edit the post:
    if request.is_ajax and request.method == "POST":
        form = CreateEditPostForm(request.POST)

        # If form is valid, get, edit and return the post text:
        if form.is_valid():
            text = form.cleaned_data["id_edit_text"]
            Post.objects.filter(id=id, user_id=request.session['_auth_user_id']).update(text=text)
            
            return JsonResponse({"result": 'ok', 'text': text})
        
        # Otherwise, return an error message:
        else:
            return JsonResponse({"error": form.errors}, status=400)

    # Otherwise, redirect to the index page:
    return JsonResponse({"error": HttpResponseBadRequest("Bad Request: no like chosen")}, status=400)

def follow(request, id):
    # If user is logged in, get the user id, the user to follow  and create a new follower:
    try:
        # Default result is 'follow'
        result = 'follow'                                              
        user = User.objects.get(id=request.session['_auth_user_id'])    
        userfollower = User.objects.get(id=id)                      
        follower = Follow.objects.get_or_create(follower=user, following=userfollower)  
        
        # If the user is already following the follower, delete the follower and change the result to 'unfollow'
        if not follower[1]:
            Follow.objects.filter(follower=user, following=userfollower).delete() 
            result = 'unfollow'
        
        # Get the total number of followers 
        totalfollowers = Follow.objects.filter(following=userfollower).count() 
    
    # Otherwise, redirect to login page:
    except KeyError:
        return HttpResponseBadRequest("Bad Request: no like chosen")
    
    # Return the result and the total number of followers:
    return JsonResponse({"result": result, "totalfollowers": totalfollowers})

def like(request, id):
    # If user is logged in, get the user id, the post id and create a new like:
    try:
        # Default result is 'like'
        css_class = 'fas fa-heart' 
        user = User.objects.get(id=request.session['_auth_user_id'])
        post = Post.objects.get(id=id)
        like = Like.objects.get_or_create(user=user, post=post)

        # If the user already liked the post, change the result to 'unlike' and delete the like
        if not like[1]:
            css_class = 'far fa-heart' 
            Like.objects.filter(user=user, post=post).delete() 

        # Get the total number of likes
        totallikes = Like.objects.filter(post=post).count()
    
    # Otherwise, redirect to login page:
    except KeyError:
        return HttpResponseBadRequest("Bad Request: no like chosen")
    
    # Return the result and the total number of likes:
    return JsonResponse({
        "like": id, "css_class": css_class, "totallikes": totallikes
    })

def profile(request, username):
    # Default value is 0
    isfollowing = 0  
    
    # Get the user object  
    profileuser = User.objects.get(username=username) 
    
    # If user is logged in, get the logged user id, 
    # check if the logged user is following the profile user,
    # get the likes of the logged user and get the posts of the profile user:  
    if request.user.is_authenticated:
        logged_user = request.session['_auth_user_id'] 
        isfollowing = Follow.objects.filter(follower=logged_user, following=profileuser).count()  
        likes = Like.objects.filter(post=OuterRef('id'), user_id=logged_user)   
        posts = Post.objects.filter(user=profileuser).order_by('postdate').annotate(current_like=Count(likes.values('id')))   
    
    # Otherwise, get all the posts of the profile user
    else:
        posts = Post.objects.filter(user=profileuser).order_by('postdate').all()  

    # Get the total number of following and followers
    totalfollowing = Follow.objects.filter(follower=profileuser).count() 
    totalfollowers = Follow.objects.filter(following=profileuser).count() 

    # Paginate the posts, get the current page number and the page object:
    paginator = Paginator(posts, MAX_PPP)   
    pagenumber = request.GET.get('page') 
    pageobj = paginator.get_page(pagenumber) 

    # Render the profile.html template with the profile user, the posts, the isfollowing value, 
    # the total number of following and followers, the new post form and the pagination:
    return render(request, "network/profile.html", {
        "userprofile": profileuser, "posts": pageobj, "isfollowing": isfollowing, 'totalfollowing': totalfollowing, 'totalfollowers': totalfollowers, 'form': CreatePostForm(), 'formedit': CreateEditPostForm()
    })

def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")
