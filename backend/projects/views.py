from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from recommendations.models import RecommendedProject

from .models import Project, SavedProject
from .serializers import SavedProjectSerializer


def truncate(value, max_length):
    if not value:
        return ''
    return value[:max_length]


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def saved_project_list_create(request):
    if request.method == 'GET':
        saved_projects = SavedProject.objects.filter(
            user=request.user
        ).select_related('project').order_by('-created_at')

        serializer = SavedProjectSerializer(saved_projects, many=True)
        return Response(serializer.data)

    recommended_project_id = request.data.get('recommended_project_id')
    if not recommended_project_id:
        return Response(
            {'detail': 'recommended_project_id가 필요합니다.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        recommended_project = RecommendedProject.objects.get(
            pk=recommended_project_id,
            session__user=request.user
        )
    except RecommendedProject.DoesNotExist:
        return Response(
            {'detail': '추천 프로젝트를 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    project, _ = Project.objects.get_or_create(
        title=recommended_project.title,
        category=recommended_project.category,
        summary=truncate(recommended_project.summary, 255),
        defaults={
            'description': recommended_project.summary,
            'difficulty': recommended_project.difficulty,
            'expected_period': recommended_project.expected_period,
            'portfolio_point': recommended_project.reason,
            'skills': recommended_project.skills,
            'detail': recommended_project.detail,
        }
    )

    saved_project = SavedProject.objects.filter(
        user=request.user,
        project=project
    ).first()

    if saved_project:
        saved_project.delete()
        return Response(
            {
                'saved': False,
                'saved_project': None,
            },
            status=status.HTTP_200_OK
        )

    saved_project = SavedProject.objects.create(
        user=request.user,
        project=project
    )

    serializer = SavedProjectSerializer(saved_project)
    return Response(
        {
            'saved': True,
            'saved_project': serializer.data,
        },
        status=status.HTTP_201_CREATED
    )


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def saved_project_delete(request, saved_project_pk):
    try:
        saved_project = SavedProject.objects.get(
            pk=saved_project_pk,
            user=request.user
        )
    except SavedProject.DoesNotExist:
        return Response(
            {'detail': '저장한 프로젝트를 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    saved_project.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
