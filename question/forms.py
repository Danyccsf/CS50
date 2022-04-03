from msilib.schema import ListBox, ListView
from django.forms import ModelForm, Select
from django.forms import ModelForm, TextInput


from .models import *

# Forms added to the project

# Add a form for the Question model
class QuestionForm(ModelForm):
    class Meta:
        model = Question
        fields = ['text', 'quizlist']
        widgets = {
            'text': TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter the Question', 
                'style': 'width: 100%'}),
            'quizlist': Select(attrs={
                    'class': 'form-control', 
                    'style': 'width: 80%', 
                    'placeholder': 'Select the Test title'}),	
        }

# Add a form for the Answer model
class AnswerForm(ModelForm):
    class Meta:
        model = Answer
        fields = ['text', 'is_correct', 'question']
        widgets = {
            'text': TextInput(attrs={
                'class': 'form-control', 
                'style': 'width: 100%', 
                'placeholder': 'Enter the Answer'}),
            'question':Select(attrs={
                'class': 'form-control', 
                'style': 'width: 100%', 
                'placeholder': 'Enter the Question'}),

        }