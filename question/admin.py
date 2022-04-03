from django.contrib import admin
from .models import *  # import Question and Answer model

# Register your models here.

# AnsweInLine is a TabularInline class that displays the Answer model
class AnswerInLine(admin.TabularInline):
    model = Answer

# QuestionAdmin is a ModelAdmin class that allows us to display questions in the admin page
class QuestionAdmin(admin.ModelAdmin):
    # [AnswerInLine] is a list of classes that are used to display answers
    inlines = [AnswerInLine]  

# Register the Question model in the admin page
admin.site.register(Question, QuestionAdmin)

# Register the Answer model in the admin page
admin.site.register(Answer)