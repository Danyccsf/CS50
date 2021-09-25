from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from .models import * 
from .forms import * 

def index(request):
    return render(request, "auctions/index.html", {
        "auctionlistings": Auctionlisting.objects.all()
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
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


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
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

# Functions added to the project
@login_required
def createlisting(request):
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        form = AuctionListingForm(request.POST, request.FILES)
        if form.is_valid():
            auctionlisting = form.save(commit=False)
            auctionlisting.seller = user
            auctionlisting.save()
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/createlisting.html", {
                "form": form
            })
    else:
        return render(request, "auctions/createlisting.html", {
            "form": AuctionListingForm()
        })

@login_required
def activelisting(request, auctionlisting_id):
    auctionlisting = Auctionlisting.objects.get(pk=auctionlisting_id)
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        if request.POST.get("button") == "Watchlist": 
            if not user.watchlist.filter(auctionlisting=auctionlisting):
                watchlist = Watchlist()
                watchlist.user = user
                watchlist.auctionlisting = auctionlisting
                watchlist.save()
            else:
                user.watchlist.filter(auctionlisting=auctionlisting).delete()
            return HttpResponseRedirect(reverse('auctionlisting', args=(auctionlisting.id,)))
        if not auctionlisting.listinginactive:
            if request.POST.get("button") == "Close": 
                auctionlisting.listinginactive = True
                auctionlisting.save()
            else:
                # Check if the bid value is valid
                try:    
                    currentprice = float(request.POST["bid"])
                    bids = auctionlisting.bids.all()
                    # Make sure the seller could not bid its own listing
                    if user.username != auctionlisting.seller.username: 
                        if (currentprice <= auctionlisting.currentprice):
                            return render(request, "auctions/auctionlisting.html", {
                                "auctionlisting": auctionlisting,
                                "form": BidForm(),
                                "message": "Invalid bid amount!"
                            })
                        form = BidForm(request.POST)
                        if form.is_valid():
                            bid = form.save(commit=False)
                            bid.user = user
                            bid.save()
                            auctionlisting.bids.add(bid)
                            auctionlisting.currentprice = currentprice
                            auctionlisting.save()
                        else:
                            return render(request, 'auctions/auctionlisting.html', {
                                "form": form
                            })
                except:
                    return render(request, "auctions/auctionlisting.html", {
                                "auctionlisting": auctionlisting,
                                "form": BidForm(),
                                "message": "Invalid data!"
                            })    
        return HttpResponseRedirect(reverse('auctionlisting', args=(auctionlisting.id,)))
    else:
        return render(request, "auctions/auctionlisting.html", {
            "auctionlisting": auctionlisting,
            "form": BidForm(),
            "category": category,
            "message": ""
        })

@login_required
def watchlist(request):
    category = Category.objects.all()
    user = User.objects.get(username=request.user)
    return render(request, "auctions/watchlist.html", {
        "watchlist": user.watchlist.all(),
        "category": category
    })

def comment(request, auctionlisting_id):
    user = User.objects.get(username=request.user)
    auctionlisting = Auctionlisting.objects.get(pk=auctionlisting_id)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = user
            comment.save()
            auctionlisting.comments.add(comment)
            auctionlisting.save()

            return HttpResponseRedirect(reverse('auctionlisting', args=(auctionlisting.id,)))
        else:
            return render(request, "auctions/comment.html", {
                "form": form,
                "auctionlisting_id": auctionlisting.id,
            })
    else:
        return render(request, "auctions/comment.html", {
            "form": CommentForm(),
            "auctionlisting_id": auctionlisting.id
        })

@login_required
def category(request):
    return render(request, 'auctions/category.html', {
        "category": Category.objects.all()
    })

# Create a new category
@login_required
def createcategory(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            category = form.save(commit=False)
            category.save()
            return HttpResponseRedirect(reverse("category"))
        else:
            return render(request, "auctions/createcategory.html", {
                "form": form
            })
    return render(request, "auctions/createcategory.html", {
                "form": CategoryForm()
    })

# Add a function for a specific category
@login_required
def specific(request, specific_id):
    specific = Category.objects.get(id=specific_id)
    auctionlisting = Auctionlisting.objects.filter(category=specific)
    return render(request, "auctions/specific.html", {
        "specific": specific,
        "auctionlisting": auctionlisting
    })
