from django.shortcuts import render, redirect
from .models import Idea, Event, Deadline, Note
from .forms import IdeaForm, EventForm, DeadlineForm, NoteForm

def dashboard(request):
    if request.method == 'POST':
        if 'add_idea' in request.POST:
            form = IdeaForm(request.POST)
            if form.is_valid():
                form.save()
        elif 'add_event' in request.POST:
            form = EventForm(request.POST)
            if form.is_valid():
                form.save()
        elif 'add_deadline' in request.POST:
            form = DeadlineForm(request.POST)
            if form.is_valid():
                form.save()
        elif 'add_note' in request.POST:
            form = NoteForm(request.POST)
            if form.is_valid():
                form.save()
        return redirect('dashboard')

    context = {
        'ideas': Idea.objects.all().order_by('-created_at'),
        'events': Event.objects.all().order_by('date'),
        'deadlines': Deadline.objects.all().order_by('due_date'),
        'notes': Note.objects.all().order_by('-created_at'),
        'idea_form': IdeaForm(),
        'event_form': EventForm(),
        'deadline_form': DeadlineForm(),
        'note_form': NoteForm(),
    }
    return render(request, 'core/dashboard.html', context)
