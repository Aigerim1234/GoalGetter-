from django.contrib import admin
from .models import Goal, Task, DailyStreak


class TaskInline(admin.TabularInline):
    model = Task
    extra = 1
    fields = ['title', 'is_completed']


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'emoji', 'progress', 'deadline', 'is_active']
    list_filter = ['category', 'is_active']
    inlines = [TaskInline]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'goal', 'is_completed']


@admin.register(DailyStreak)
class DailyStreakAdmin(admin.ModelAdmin):
    list_display = ['date']