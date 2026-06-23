from django.conf import settings
from django.db import models


class Project(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', '쉬움'),
        ('normal', '보통'),
        ('hard', '어려움'),
    ]

    title = models.CharField(max_length=100)

    category = models.CharField(
        max_length=30,
        blank=True
    )

    summary = models.CharField(
        max_length=255,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        blank=True
    )

    expected_period = models.CharField(
        max_length=30,
        blank=True
    )

    portfolio_point = models.TextField(
        blank=True
    )

    skills = models.JSONField(
        default=list,
        blank=True
    )

    detail = models.JSONField(
        default=dict,
        blank=True
    )

    thumbnail_url = models.CharField(
        max_length=255,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'projects'

    def __str__(self):
        return self.title


class SavedProject(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='saved_projects'
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='saved_by_users'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'saved_projects'
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'project'],
                name='unique_saved_project'
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.project}'
