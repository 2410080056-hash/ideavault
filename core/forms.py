from django import forms
from .models import Idea, Event, Deadline, Note

class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        fields = ['title', 'description']
        widgets = {
             'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Idea Title'}),
             'description': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Describe your idea...', 'rows': 3}),
        }

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'type']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Event Title'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Details...', 'rows': 3}),
            'date': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
        }

class DeadlineForm(forms.ModelForm):
    class Meta:
        model = Deadline
        fields = ['title', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Dealine Title'}),
            'due_date': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local'}),
        }

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['content', 'is_to_follow']
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Write a note...', 'rows': 2}),
            'is_to_follow': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
        }
