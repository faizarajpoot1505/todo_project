from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'created_at', 'completed')
    prepopulated_fields = {'slug': ('title',)}  # optional, slug auto-generate
