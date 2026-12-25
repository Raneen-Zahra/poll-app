# Create your models here.

import datetime

from django.contrib import admin
from django.db import models
from django.utils import timezone


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    # The time and date are called timestamps. Django provides a DateTimeField for storing timestamps.
    #  The first positional argument is an optional human-readable name. If you don’t provide it,
    #  Django will automatically create it using the field’s attribute name, converting underscores to spaces.
    #  In this case, the human-readable name is “date published”.
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.question_text
    
    def was_published_recently(self):
        return timezone.now() - datetime.timedelta(days=1) <= self.pub_date <= timezone.now()
    
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now


class Choice(models.Model):
    #the field below is a ForeignKey, which tells Django each Choice is related to a single Question.
    #  The ForeignKey requires two positional arguments: the class to which the model is related and the on_delete option.
    #the on_delete option tells Django what to do with the Choices when the referenced Question is deleted. 
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
