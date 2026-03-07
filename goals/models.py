from django.db import models


class Goal(models.Model):
    CATEGORY_CHOICES = [
        ('health', 'Здоровье'),
        ('learning', 'Обучение'),
        ('work', 'Работа'),
        ('finance', 'Финансы'),
        ('personal', 'Личное'),
    ]

    title = models.CharField(max_length=255, verbose_name='Название')
    description = models.TextField(blank=True, verbose_name='Описание')
    category = models.CharField(
        max_length=20, choices=CATEGORY_CHOICES,
        default='personal', verbose_name='Категория'
    )
    emoji = models.CharField(max_length=10, default='🎯')
    deadline = models.DateField(null=True, blank=True, verbose_name='Дедлайн')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Цель'
        verbose_name_plural = 'Цели'

    def __str__(self):
        return self.title

    @property
    def progress(self):
        total = self.tasks.count()
        if total == 0:
            return 0
        done = self.tasks.filter(is_completed=True).count()
        return round(done / total * 100)


class Task(models.Model):
    goal = models.ForeignKey(
        Goal, on_delete=models.CASCADE,
        related_name='tasks', verbose_name='Цель'
    )
    title = models.CharField(max_length=255, verbose_name='Задача')
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DailyStreak(models.Model):
    date = models.DateField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.date)