#from tabnanny import verbose
from django.contrib.auth.models import AbstractUser
from django.db import models

import random

# Create your models here.

LEVELS = (              
    ('easy', 'easy'),
    ('medium', 'medium'),
    ('hard', 'hard'),
)

class User(AbstractUser): 
    pass

class Category(models.Model):                     
    category = models.CharField(max_length=64)
    catimage = models.ImageField(upload_to='images/', blank=True)

    def __str__(self):
        return f"{self.id} {self.category}"

class Quizlist(models.Model):       
    text = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="similarcategory")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="author")
    image =  models.ImageField(upload_to='images/', blank=True, null=True)
    num_questions = models.IntegerField(null=True)                                  
    time = models.IntegerField(help_text="Quiz duration in minutes", null=True)     
    pass_score = models.IntegerField(help_text="pass score in %", null=True)        
    level = models.CharField(max_length=6, choices=LEVELS, null=True)               

    def __str__(self):
        return f"{self.text} author: {self.author} category: {self.category}"
    
    def get_question(self): 
        questions = list(self.question_set.all())
        # Randomize the order of the questions
        random.shuffle(questions)
        # Reverse relationship. The limit of questions is num_questions         
        return questions[:self.num_questions]

class Specific(models.Model):   
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="spcategory")
    quizlist = models.ForeignKey(Quizlist, on_delete=models.CASCADE, related_name="quizlist")

    def __str__(self):
        return f"{self.category.id} - {self.quizlist.id}"
