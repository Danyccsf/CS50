from django.db import models

# import settings, quiz and User model
from quiz.models import *                
from django.conf import settings                
User = settings.AUTH_USER_MODEL                 

# Create your models here.

class Result(models.Model):
    quizlist = models.ForeignKey(Quizlist, on_delete=models.CASCADE)    
    user = models.ForeignKey(User, on_delete=models.CASCADE)    
    score = models.FloatField()         

    # return the primary key
    def __str__(self):
        return str(self.pk)     