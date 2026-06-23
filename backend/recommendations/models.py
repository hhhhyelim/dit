from django.conf import settings
from django.db import models


class ProjectRecommendationSession(models.Model):
    STATUS_CHOICES = [
        ('pending', '대기'),
        ('in_progress', '진행 중'),
        ('completed', '완료'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='project_recommendation_sessions'
    )

    dbti_result = models.ForeignKey(
        'dbti.DbtiTestResult',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='project_recommendation_sessions'
    )

    desired_idea = models.TextField(blank=True)

    expected_period = models.CharField(
        max_length=30,
        blank=True
    )

    service_purpose = models.CharField(
        max_length=30,
        blank=True
    )

    preferred_difficulty = models.CharField(
        max_length=20,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='in_progress'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'project_recommendation_sessions'

    def __str__(self):
        return f'프로젝트 추천 세션 #{self.pk}'


class RecommendationMessage(models.Model):
    SENDER_CHOICES = [
        ('user', '사용자'),
        ('bot', '챗봇'),
    ]

    session = models.ForeignKey(
        ProjectRecommendationSession,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    sender = models.CharField(
        max_length=20,
        choices=SENDER_CHOICES
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'recommendation_messages'
        ordering = ['created_at']

    def __str__(self):
        return f'[{self.sender}] {self.message[:30]}'


class RecommendedProject(models.Model):
    session = models.ForeignKey(
        ProjectRecommendationSession,
        on_delete=models.CASCADE,
        related_name='recommended_projects'
    )

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=30, blank=True)
    summary = models.CharField(max_length=255, blank=True)
    difficulty = models.CharField(max_length=20, blank=True)
    expected_period = models.CharField(max_length=30, blank=True)
    skills = models.JSONField(default=list)
    reason = models.TextField(blank=True)
    detail = models.JSONField(default=dict, blank=True)
    rank = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'recommended_projects'
        ordering = ['rank']

    def __str__(self):
        return f'{self.session_id}번 세션 - {self.rank}순위: {self.title}'
