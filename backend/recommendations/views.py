from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import ProjectRecommendationSession, RecommendationMessage
from .serializers import ProjectRecommendationSessionSerializer
from .services import AiResponseTimeoutError, generate_bot_response

from dbti.models import DbtiTestResult


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def session_list_create(request):
    if request.method == 'GET':
        sessions = ProjectRecommendationSession.objects.filter(
            user=request.user
        ).order_by('-updated_at')

        serializer = ProjectRecommendationSessionSerializer(sessions, many=True)
        return Response(serializer.data)

    latest_dbti_result = DbtiTestResult.objects.filter(
        user=request.user
    ).order_by('-created_at').first()

    serializer = ProjectRecommendationSessionSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        session = serializer.save(
            user=request.user,
            dbti_result=latest_dbti_result
        )

        return Response(
            ProjectRecommendationSessionSerializer(session).data,
            status=status.HTTP_201_CREATED
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def session_detail(request, session_pk):
    try:
        session = ProjectRecommendationSession.objects.get(
            pk=session_pk,
            user=request.user
        )
    except ProjectRecommendationSession.DoesNotExist:
        return Response(
            {'detail': '상담 세션을 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = ProjectRecommendationSessionSerializer(session)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def message_create(request, session_pk):
    user_message = request.data.get('message')

    if not user_message:
        return Response(
            {'detail': '메시지를 입력해주세요.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        session = ProjectRecommendationSession.objects.get(
            pk=session_pk,
            user=request.user
        )
    except ProjectRecommendationSession.DoesNotExist:
        return Response(
            {'detail': '상담 세션을 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    RecommendationMessage.objects.create(
        session=session,
        sender='user',
        message=user_message
    )

    chat_history = RecommendationMessage.objects.filter(
        session=session
    ).order_by('created_at')

    try:
        result = generate_bot_response(chat_history)
    except AiResponseTimeoutError as e:
        print('AI TIMEOUT:', e)
        return Response(
            {'detail': 'AI 응답 시간이 초과되었습니다. 잠시 후 다시 시도해주세요.'},
            status=status.HTTP_504_GATEWAY_TIMEOUT
        )
    except Exception as e:
        print('AI ERROR:', e)
        return Response(
            {'detail': 'AI 응답 생성 중 오류가 발생했습니다.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    bot_message_text = result.get('message', '')
    projects_data = result.get('projects', [])
    quick_options = result.get('quick_options', [])
    recommendation_reason = result.get('recommendation_reason', '')

    bot_message = RecommendationMessage.objects.create(
        session=session,
        sender='bot',
        message=bot_message_text
    )

    # 추천 프로젝트 저장
    from .models import RecommendedProject
    saved_projects = []
    for project in projects_data:
        # title 없으면 저장 안 함
        if not project.get('title'):
            continue
        rp = RecommendedProject.objects.create(
            session=session,
            title=project.get('title', ''),
            category=project.get('category', ''),
            summary=project.get('summary', ''),
            difficulty=project.get('difficulty', ''),
            expected_period=project.get('expected_period', ''),
            skills=project.get('skills', []),
            reason=project.get('reason', ''),
            detail=project.get('detail', {}),
            rank=project.get('rank', 0),
        )
        saved_projects.append(rp)

    session.save()

    from .serializers import RecommendedProjectSerializer
    return Response(
    {
        'message': {
        'id': bot_message.id,
        'sender': bot_message.sender,
        'message': bot_message_text,
        'created_at': bot_message.created_at,
        'quick_options': quick_options,
        'recommendation_reason': recommendation_reason,
    },
        'projects': RecommendedProjectSerializer(saved_projects, many=True).data
    },
    status=status.HTTP_201_CREATED
)
