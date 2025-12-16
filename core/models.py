from django.db import models

class Idea(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Event(models.Model):
    TYPE_CHOICES = [
        ('event', 'Event'),
        ('opportunity', 'Opportunity'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='event')

    def __str__(self):
        return self.title

class Deadline(models.Model):
    title = models.CharField(max_length=200)
    due_date = models.DateTimeField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Note(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_to_follow = models.BooleanField(default=False, verbose_name="To Follow")

    def __str__(self):
        return self.content[:50]
