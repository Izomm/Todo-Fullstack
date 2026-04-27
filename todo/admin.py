from django.contrib import admin
from .models import Task, Prompt

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['user','task' ]
    # pass


@admin.register(Prompt)
class PromptAdmin(admin.ModelAdmin):
    list_display = ['user','prompt', 'response', 'created_at' ]
    # pass

