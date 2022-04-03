from django.forms import ModelForm, Select
from django.forms import ModelForm, TextInput

from .models import *

# Forms added to the project
class QuizListForm(ModelForm): 
    class Meta: 
        model = Quizlist
        fields = ['text', 'category', 'image', 'num_questions', 'time', 'pass_score', 'level']
        widgets = {
            'text': TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter the Test name', 
                'style': 'width: 80%'}),
            'category': Select(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the category'}),
            'num_questions': TextInput(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the number of questions'}),
            'time': TextInput(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the time'}),
            'pass_score': TextInput(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the pass score'}),
            'level': Select(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the level'}),
        }

class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ['category', 'catimage']
        widgets = {
            'category': TextInput(attrs={
                'class': 'form-control', 'style': 'width: 50%', 'placeholder': 
                'Enter the category'}),
        }
