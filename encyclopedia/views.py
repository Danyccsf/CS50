import markdown2                                    # Entry page
from markdown2 import Markdown                      # Entry page

from django.shortcuts import render

from django.http import HttpResponseRedirect        # Search
from django.urls import reverse                     # Search

from django import forms                            # New page

import secrets                                      # Random page

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, entry):                          # Entry page:          
    markdowner = Markdown()
    entryPage = util.get_entry(entry)               # call the get_entry function from util.py 
    if entryPage is None:
        return render(request, "encyclopedia/noEntry.html", {  # if we get None we render noEntry.html
            "entryTitle": entry    
        })
    else:
        return render(request, "encyclopedia/entry.html", {     # if the entryPage exists, we render that entryPage
            "entry": markdowner.convert(entryPage),             # convert the markdown to the html content
            "entryTitle": entry                                 # put the title as a parameter
        })

class NewEntryForm(forms.Form):                     # New page: the form and its fields
    title = forms.CharField(label="Entry title", widget=forms.TextInput(attrs={'class' : 'form-control col-md-8 col-lg-8'}))
    content = forms.CharField(widget=forms.Textarea(attrs={'class' : 'form-control col-md-8 col-lg-8', 'rows' : 10}))
    edit = forms.BooleanField(initial=False, widget=forms.HiddenInput(), required=False)

def newEntry(request):                              # New page
    if request.method == "POST":
        form = NewEntryForm(request.POST)           # we send a new entry
        if form.is_valid():
            title = form.cleaned_data["title"]      # capture the title
            content = form.cleaned_data["content"]  # capture the content
            if(util.get_entry(title) is None or form.cleaned_data["edit"] is True):  # if that page doesn't exits or we are editing it
                util.save_entry(title,content)                                       # save it
                return HttpResponseRedirect(reverse("entry", kwargs={'entry': title}))      # go to the new page or the edited one
            else:
                return render(request, "encyclopedia/newEntry.html", {
                "form": form,       # return the form
                "existing": True,   # this page already exits
                "entry": title      # return the entry
                })
        else:
            return render(request, "encyclopedia/newEntry.html", {
            "form": form,
            "existing": False
            })
    else:
        return render(request,"encyclopedia/newEntry.html", {   # render the newEntry page
            "form": NewEntryForm(),                             # send a new instance of this class
            "existing": False                                   # parameter to show or not the error
        })

def edit(request, entry):                           # Edit page:
    entryPage = util.get_entry(entry)               # capture the entry
    if entryPage is None:                           # if it doesn't exist it gets an error message 
        return render(request, "encyclopedia/noEntry.html", {      
            "entryTitle": entry    
        })
    else:
        form = NewEntryForm()                       # create a new form
        form.fields["title"].initial = entry     
        form.fields["title"].widget = forms.HiddenInput()       # as we cannot edit the title, we hide it
        form.fields["content"].initial = entryPage              # add the content of the page
        form.fields["edit"].initial = True                      # enable edit flag
        return render(request, "encyclopedia/newEntry.html", {  # a new entry page is rendering it to edit it
            "form": form,                                       # form with the information filled
            "edit": form.fields["edit"].initial,                # it will be edited
            "entryTitle": form.fields["title"].initial          # it is the title
        })       

def random(request):                                # random page
    entries = util.list_entries()                   # brings the entries
    randomEntry = secrets.choice(entries)           # choose one of the entries
    return HttpResponseRedirect(reverse("entry", kwargs={'entry': randomEntry}))        # call the page to be rendered
    
def search(request):                                # search
    value = request.GET.get('q','')                 # capture the query parameter
    if(util.get_entry(value) is not None):          # check if there is a page with the title like we typed
        return HttpResponseRedirect(reverse("entry", kwargs={'entry': value }))
    else:                                           # create a list with the entries that have this value
        subStringEntries = []                       # inside the title of the entries
        for entry in util.list_entries():           # compare if the value we typed is part of this title
            if value.upper() in entry.upper():      # upper method avoid error if we use capital letters
                subStringEntries.append(entry)      # add this entry to our list

        return render(request, "encyclopedia/index.html", {
        "entries": subStringEntries,        # show only the entries that have our value as a substring
        "search": True,                     # flag to indicate that is a search view
        "value": value                      # sent the value we typed
    })
