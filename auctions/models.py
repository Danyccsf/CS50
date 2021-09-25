from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone

class User(AbstractUser):
    pass

# Number models added for the project = 6
class Bid(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="userbid")
    bid = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.user} {self.bid}"

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="usercomment")
    comment = models.CharField(max_length=512)
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user} {self.comment}"

class Category(models.Model):                     
    category = models.CharField(max_length=64)

    def __str__(self):
        return f"{self.id} {self.category}"

class Auctionlisting(models.Model):
    title = models.CharField(max_length=64)
    description = models.CharField(max_length=256)
    currentprice = models.FloatField(blank=True, null=True)
    bids = models.ManyToManyField(Bid, blank=True, related_name="bids")
    comments = models.ManyToManyField(Comment, blank=True, related_name="comments")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="similarcategory")
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sellers")
    image = models.ImageField(null=True, blank=True)
    listinginactive = models.BooleanField(default=False)
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} Current Price: {self.currentprice} Seller: {self.seller}"

class Watchlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="watchlist")
    auctionlisting = models.ForeignKey(Auctionlisting, on_delete=models.CASCADE, related_name="auctionlisting")

    def __str__(self):
        return f"{self.user.username} - {self.auctionlisting.id}"

class Specific(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="spcategory")
    auctionlisting = models.ForeignKey(Auctionlisting, on_delete=models.CASCADE, related_name="spauctionlisting")

    def __str__(self):
        return f"{self.category.id} - {self.auctionlisting.id}"