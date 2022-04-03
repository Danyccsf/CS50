from django.db import models

from quiz.models import *

# Create your models here.

class Question(models.Model):
    text = models.CharField(max_length=180)
    quizlist = models.ForeignKey(Quizlist, on_delete=models.CASCADE)
    date_created = models.DateTimeField(auto_now_add=True)    

    # String representation method of the object
    def __str__(self):
        return str(self.text)
    
    # get_answers method returns a list of answer objects associated with the question object
    def get_answer(self):
        # answer_set is a reverse relationship of the Answer model
        # The general rule is a lowercase version of the model name, followed by "_set
        answers = list(self.answer_set.all())
        # Randomize the order of the answers
        random.shuffle(answers)
        return answers

class Answer(models.Model):
    text = models.CharField(max_length=180)
    is_correct = models.BooleanField(default=False)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Question: {self.question.text}, Answer: {self.text}, is_correct: {self.is_correct}"