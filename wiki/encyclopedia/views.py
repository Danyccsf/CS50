import markdown2                                    # Required for Entry page
from markdown2 import Markdown                      # Requiered for Entry page

from django.shortcuts import render

from django.http import HttpResponseRedirect        # Added for the Search section
from django.urls import reverse                     # Added for the Search section

from django import forms                            # To create a New page

import secrets                                      # Required for selecting a Random page

from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, entry):                                      # Entry page:          
    markdownvar = Markdown()                                    # Each entry will be saved as a Markdown file
    EPage = util.get_entry(entry)                               # store the entry we typed in a variable
    # if the entry Page exists, render that entry Page
    if EPage:                                                   
        return render(request, "encyclopedia/entry.html", {     
            "entry": markdownvar.convert(EPage),                # convert the markdown to the html content
            "eTitle": entry                                     # put the title as a parameter   
        })
    # Otherwiase, if we get None, we render noEntry.html
    else:
        return render(request, "encyclopedia/noEntry.html", {   
            "eTitle": entry 
        })

def search(request):                                            # Search
    # Store the query parameter we type in a variable
    query = request.GET.get('q','')                             
    
    # if there is no a page with the title we typed, create a entries list with the query inside the entries title
    if(util.get_entry(query) is None):                          
        subString = [] 

        # for each entry in the list of entries, if the query we typed is part of this title, add this entry to the list.
        for entry in util.list_entries():                       
            if query.upper() in entry.upper():                  # Upper method let us use capital letters 
                subString.append(entry)                    

        # Render de index page                                                        
        return render(request, "encyclopedia/index.html", {     
        "entries": subString,                                   # show the entries that have our query as a substring
        "search": True,                                         # flag to indicate that is a search view
        "query": query                                          # send the query we typed
        })

    # Otherwise, if there is a query, return this query page.
    else:                                                                                      
        return HttpResponseRedirect(reverse("entry", kwargs={'entry': query }))

# New page: the NewEntryForm class has three fields: title, content and edit
class NewForm(forms.Form):                    
    title = forms.CharField(label="Entry title", 
        widget=forms.TextInput(attrs={'class' : 'form-control col-md-8 col-lg-8'}))
    # textarea
    content = forms.CharField(widget=forms.Textarea(attrs={'class' : 'form-control col-md-8 col-lg-8', 'rows' : 10}))

    edit = forms.BooleanField(initial=False, widget=forms.HiddenInput(), required=False)

def newEntry(request):                                          # New page
    # If we send a new entry and if form is valid, save the title and the content
    if request.method == "POST":
        form = NewForm(request.POST)                            
        if form.is_valid():
            title = form.cleaned_data["title"]      
            content = form.cleaned_data["content"] 

            # if we edit the page or it doesn't exist, save the page and go to the new page or the edited one
            if(form.cleaned_data["edit"] is True or util.get_entry(title) is None):
                util.save_entry(title, content)                                     
                return HttpResponseRedirect(reverse("entry", kwargs={'entry': title}))      
            else:
                # Otherwise, if the page exists, render the newEntry page
                return render(request, "encyclopedia/newEntry.html", {  
                "form": form,       # return the form
                "existing": True,   # this flag indicates this page already exits to show an error
                "entry": title      # return the entry
                })
        # Otherwise, if the form is invalid, render the newEntry page 
        else:
            return render(request, "encyclopedia/newEntry.html", {  
            "form": form,
            "existing": False       
            })
    # Otherwise, if we aren't sending a new entry, render the newEntry page
    else:                           
        return render(request,"encyclopedia/newEntry.html", {    
            "form": NewForm(),   # send a new instance of this class
            "existing": False         # parameter to not show the error
        })

def edit(request, entry):                                       # Edit page:
    EPage = util.get_entry(entry)                               # save the entry on a variable

    # if the entry doesn't exist, render noEntry page and get an error message 
    if EPage is None:                                           
        return render(request, "encyclopedia/noEntry.html", {      
            "eTitle": entry    
        })

    # if the page exists, create a new form
    if EPage:                                                     
        form = NewForm()                                   
        form.fields["title"].initial = entry                    # add the title of the page
        form.fields["title"].widget = forms.HiddenInput()       # the title wouldn't be edited, so we hide it
        form.fields["content"].initial = EPage                  # add the content of the page
        form.fields["edit"].initial = True                      # enable an edit flag

        # render a new entry page to edit it
        return render(request, "encyclopedia/newEntry.html", {  
            "form": form,                                       # form with the information filled
            "edit": form.fields["edit"].initial,                # it will be edited
            "eTitle": form.fields["title"].initial              # it is the title
        }) 
    # Otherwise, render noEntry page and get an error message 
    else:                                           
        return render(request, "encyclopedia/noEntry.html", {      
            "eTitle": entry    
        })

def random(request):                                            # random page
    entries = util.list_entries()                               # get the entries
    # choose one of the entries
    randomPage = secrets.choice(entries)                        
    # call the page to be rendered
    return HttpResponseRedirect(reverse("entry", kwargs={'entry': randomPage}))   
    

