from datetime import date, timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone

from .models import Goal, Task, DailyStreak
from .serializers import GoalSerializer, TaskSerializer, DashboardSerializer


class DashboardView(APIView):
    def get(self, request):
        goals = Goal.objects.filter(is_active=True).prefetch_related('tasks')

        # Общий прогресс — среднее по всем целям
        progresses = [g.progress for g in goals]
        overall = round(sum(progresses) / len(progresses)) if progresses else 0

        # Всего выполненных задач
        total_done = Task.objects.filter(is_completed=True).count()

        # Серия дней подряд
        streak = 0
        check = date.today()
        while DailyStreak.objects.filter(date=check).exists():
            streak += 1
            check -= timedelta(days=1)

        # Последние 7 дней для визуализации
        week = []
        for i in range(6, -1, -1):
            d = date.today() - timedelta(days=i)
            week.append(DailyStreak.objects.filter(date=d).exists())

        data = {
            'goals': goals,
            'total_tasks_done': total_done,
            'overall_progress': overall,
            'streak_days': streak,
            'streak_week': week,
        }
        return Response(DashboardSerializer(data).data)


class GoalListCreateView(APIView):
    def get(self, request):
        goals = Goal.objects.filter(is_active=True).prefetch_related('tasks')
        return Response(GoalSerializer(goals, many=True).data)

    def post(self, request):
        serializer = GoalSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GoalDetailView(APIView):
    def get_object(self, pk):
        try:
            return Goal.objects.get(pk=pk)
        except Goal.DoesNotExist:
            return None

    def get(self, request, pk):
        goal = self.get_object(pk)
        if not goal:
            return Response({'error': 'Не найдено'}, status=404)
        return Response(GoalSerializer(goal).data)

    def put(self, request, pk):
        goal = self.get_object(pk)
        if not goal:
            return Response({'error': 'Не найдено'}, status=404)
        serializer = GoalSerializer(goal, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        goal = self.get_object(pk)
        if not goal:
            return Response({'error': 'Не найдено'}, status=404)
        goal.is_active = False
        goal.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class TaskToggleView(APIView):
    def post(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return Response({'error': 'Не найдено'}, status=404)

        task.is_completed = not task.is_completed
        task.completed_at = timezone.now() if task.is_completed else None
        task.save()

        if task.is_completed:
            DailyStreak.objects.get_or_create(date=date.today())

        return Response(TaskSerializer(task).data)