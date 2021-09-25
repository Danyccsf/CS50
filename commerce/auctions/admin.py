from django.contrib import admin

from .models import * #Danyvalcal

# Register your models here.

# Danyvalcal
admin.site.register(User)
admin.site.register(Bid)
admin.site.register(Comment)
admin.site.register(Auctionlisting)
admin.site.register(Category)

# for listing page, only show the bids allocated to it