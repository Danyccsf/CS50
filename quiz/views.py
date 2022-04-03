from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from question.models import *
from result.models import *
from .models import *
from .forms import * 
from question.forms import *

def index(request):
    return render(request, "quiz/index.html", {
        "quizlist": Quizlist.objects.all()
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
            return render(request, "quiz/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "quiz/login.html")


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
            return render(request, "quiz/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "quiz/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "quiz/register.html")

@login_required
def createlist(request):  
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        form = QuizListForm(request.POST, request.FILES or None)
        if form.is_valid():
            quizlist = form.save(commit=False)
            quizlist.author = user
            quizlist.save()
            return HttpResponseRedirect(reverse("index"))
        else:
            form = QuizListForm()
            return render(request, "quiz/createlist.html", {
                "form": form
            })
    else:
        return render(request, "quiz/createlist.html", {
            "form": QuizListForm()
        })

# Function for creating questions
@login_required
def createquestion(request):
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        form = QuestionForm(request.POST, request.FILES or None) 
        if form.is_valid():
            question = form.save(commit=False)
            question.author = user
            question.save()
            return HttpResponseRedirect(reverse("testfactory"))
        else:
            return render(request, "quiz/createquestion.html", {
                "form": form
            })
    else:
        return render(request, "quiz/createquestion.html", {
                "form": QuestionForm()
    })

# Function for creating answers
@login_required
def createanswer(request):
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        form = AnswerForm(request.POST, request.FILES or None) 
        if form.is_valid():
            answer = form.save(commit=False)
            answer.author = user
            answer.save()
            return HttpResponseRedirect(reverse("testfactory"))
        else:
            return render(request, "quiz/createanswer.html", {
                "form": form
            })
    else:
        return render(request, "quiz/createanswer.html", {
                "form": AnswerForm()
    })

@login_required
def activelist(request, quizlist_id): 
    quizlist = Quizlist.objects.get(pk=quizlist_id)
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        return HttpResponseRedirect(reverse('quizlist', args=(quizlist.id,)))
    else:
        return render(request, "quiz/quizlist.html", {
            "quizlist": quizlist,
            "category": category,
            "message": ""
    })

@login_required
def testfactory(request):
    return render(request, "quiz/testfactory.html")

@login_required                                
def quiz_view(request, pk): # This fuction gets the quizlist and renders
    quizlist = Quizlist.objects.get(pk=pk)
    return render(request, 'quiz/quiz.html', {'obj':quizlist}) 

@login_required  
def quizdata_view(request, pk):
    quizlist = Quizlist.objects.get(pk=pk)
    # create an empty questions list                   
    questions = []                                                                    
    # For each question in the questions for this test
    for question in quizlist.get_question():
        # create an empty dictionary for answers           
        answers = [] 
        # For each answer in the the answers for this question                               
        for answer in question.get_answer(): 
            # append answer to answers list              
            answers.append(answer.text)
        # append a key question and assign it a list of answers             
        questions.append({str(question): answers})  
    
    # return a json response with the questions list and the time limit
    return JsonResponse({                           
        'data': questions,                          
        'time': quizlist.time,                          
}) 

@login_required
def savequiz_view(request, pk):  
    # If ajax request, create a list to store questions and get POST data                             
    if request.is_ajax():                                   
        questions = []                                      
        data = request.POST 

        # Convert query dict in an ordinary dict and remove csrfmiddlewaretoken from POST data                                 
        data_ = dict(data.lists())                                                                                         
        data_.pop('csrfmiddlewaretoken')                                                         
        
        # For each key in POST data_, print key, get the Question object
        # and append the Question object to questions list  
        for k in data_.keys():                            
            print('key: ', k)                             
            question = Question.objects.get(text=k)  
            questions.append(question)                     
        print(questions)                                    

        # Get the user and the the test object
        user = request.user                                 
        quizlist = Quizlist.objects.get(pk=pk)                                                 

        # Initialize score, set the percentage factor, list to store results 
        # and initialize correct_answer
        score = 0                                           
        factor = 100 / quizlist.num_questions                     
        results = []                                     
        correct_answer = None                               

        # For each question in questions list, get the answer selected by the user
        for q in questions:                               
            a_selected = request.POST.get(q.text) 
            
            # If answer_selected is not empty, get all answers for this question
            if a_selected != "":                       
                question_answers = Answer.objects.filter(question=q) 

                # For each answer in questions_answers list,
                for a in question_answers: 
                    # If the answer is equal to the answer selected by the user,            
                    if a_selected == a.text: 
                        # If answer is correct, add 1 to score and assign it to correct_answer      
                        if a.is_correct:                  
                            score += 1                      
                            correct_answer = a.text 
                    # Otherwise, if the answer is correct, assign it to correct_answer    
                    else:
                        if a.is_correct:                  
                            correct_answer = a.text        
                
                # Append a key question and assign it the value of the list of answers
                results.append({str(q): {'correct_answer': correct_answer, 
                                        'answer_selected': a_selected}}) 
            else:
                # Append a key question and assign it the value of 'No answer selected'  
                results.append({str(q): 'No answer selected'}) 
        
        # calculate score and percentage
        scoref = score * factor                             
        print(score)                                          
       
        # Create a Result object with arguments user, quiz, score
        Result(quizlist=quizlist, user=user, score=scoref)

        if scoref >= quizlist.pass_score: 
            return JsonResponse({'passed': True, 'score': scoref, 
                                'results': results}) 
        else:
            return JsonResponse({'passed': False, 'score': scoref, 
                                'results': results})

@login_required
def category(request):
    return render(request, 'quiz/category.html', {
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
            return render(request, "quiz/createcategory.html", {
                "form": form
            })
    return render(request, "quiz/createcategory.html", {
                "form": CategoryForm()
    })

# Add a function for a specific category
@login_required
def specific(request, specific_id):
    specific = Category.objects.get(id=specific_id)
    quizlist = Quizlist.objects.filter(category=specific)
    return render(request, "quiz/specific.html", {
        "specific": specific,
        "quizlist": quizlist
    })

