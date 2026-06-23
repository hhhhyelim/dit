from rest_framework import serializers
from .models import (
    ProjectRecommendationSession,
    RecommendationMessage,
    RecommendedProject,
)


class RecommendationMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecommendationMessage
        fields = [
            'id',
            'sender',
            'message',
            'created_at',
        ]


class RecommendedProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecommendedProject
        fields = [
            'id',
            'title',
            'category',
            'summary',
            'difficulty',
            'expected_period',
            'skills',
            'reason',
            'detail',
            'rank',
            'created_at',
        ]


class ProjectRecommendationSessionSerializer(serializers.ModelSerializer):
    messages = RecommendationMessageSerializer(many=True, read_only=True)
    recommended_projects = RecommendedProjectSerializer(many=True, read_only=True)

    class Meta:
        model = ProjectRecommendationSession
        fields = [
            'id',
            'user',
            'dbti_result',
            'desired_idea',
            'expected_period',
            'service_purpose',
            'preferred_difficulty',
            'status',
            'created_at',
            'updated_at',
            'messages',
            'recommended_projects',
        ]
        read_only_fields = [
            'id',
            'user',
            'status',
            'created_at',
            'updated_at',
            'messages',
            'recommended_projects',
        ]
