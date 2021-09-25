from django.forms import ModelForm

from .models import *

# Forms added to the project
class AuctionListingForm(ModelForm):
    class Meta:
        model = Auctionlisting
        fields = ['title', 'currentprice', 'description', 'category', 'image']

class BidForm(ModelForm):
    class Meta:
        model = Bid
        fields = ["bid"]

class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ["comment"]

class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ["category"]
