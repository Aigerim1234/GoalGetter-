from rest_framework import serializers
from .models import Goal, Task, DailyStreak


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'is_completed', 'completed_at', 'created_at']


class GoalSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    progress = serializers.ReadOnlyField()
    tasks_total = serializers.SerializerMethodField()
    tasks_done = serializers.SerializerMethodField()

    class Meta:
        model = Goal
        fields = [
            'id', 'title', 'description', 'category', 'emoji',
            'deadline', 'created_at', 'is_active',
            'progress', 'tasks', 'tasks_total', 'tasks_done',
        ]

    def get_tasks_total(self, obj):
        return obj.tasks.count()

    def get_tasks_done(self, obj):
        return obj.tasks.filter(is_completed=True).count()


class DashboardSerializer(serializers.Serializer):
    goals = GoalSerializer(many=True)
    total_tasks_done = serializers.IntegerField()
    overall_progress = serializers.IntegerField()
    streak_days = serializers.IntegerField()
    streak_week = serializers.ListField(child=serializers.BooleanField())