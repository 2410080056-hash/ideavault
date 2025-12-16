from django.contrib import admin
from .models import Idea, Event, Deadline, Note

@admin.register(Idea)
class IdeaAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'description')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'type')
    list_filter = ('type', 'date')
    search_fields = ('title', 'description')

@admin.register(Deadline)
class DeadlineAdmin(admin.ModelAdmin):
    list_display = ('title', 'due_date', 'is_completed')
    list_filter = ('due_date', 'is_completed')
    search_fields = ('title',)

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('content_preview', 'created_at', 'is_to_follow')
    list_filter = ('is_to_follow', 'created_at')
    
    def content_preview(self, obj):
        return obj.content[:50]
