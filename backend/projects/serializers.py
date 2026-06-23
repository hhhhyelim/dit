from rest_framework import serializers

from .models import Project, SavedProject


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'category',
            'summary',
            'description',
            'difficulty',
            'expected_period',
            'portfolio_point',
            'thumbnail_url',
            'skills',
            'detail',
            'created_at',
            'updated_at',
        ]


class SavedProjectSerializer(serializers.ModelSerializer):
    project = ProjectSerializer(read_only=True)

    class Meta:
        model = SavedProject
        fields = [
            'id',
            'project',
            'created_at',
        ]
