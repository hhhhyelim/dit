from django.contrib.auth import authenticate, get_user_model
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token

from .serializers import (
    SignupSerializer,
    UserSerializer,
    MyPageSerializer,
    MyPageUpdateSerializer,
    PasswordChangeSerializer,
    AccountDeleteSerializer,
)


User = get_user_model()


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': '회원가입이 완료되었습니다.',
            'token': token.key,
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([AllowAny])
def check_email(request):
    email = request.query_params.get('email', '').strip()

    if not email:
        return Response({
            'message': '이메일을 입력해주세요.'
        }, status=status.HTTP_400_BAD_REQUEST)

    is_taken = User.objects.filter(email=email).exists()

    return Response({
        'available': not is_taken,
        'message': '이미 사용 중인 이메일입니다.' if is_taken else '사용 가능한 이메일입니다.'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def check_nickname(request):
    nickname = request.query_params.get('nickname', '').strip()

    if not nickname:
        return Response({
            'message': '닉네임을 입력해주세요.'
        }, status=status.HTTP_400_BAD_REQUEST)

    is_taken = User.objects.filter(nickname=nickname).exists()

    return Response({
        'available': not is_taken,
        'message': '이미 사용 중인 닉네임입니다.' if is_taken else '사용 가능한 닉네임입니다.'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response({
            'message': '이메일과 비밀번호를 입력해주세요.'
        }, status=status.HTTP_400_BAD_REQUEST)

    try:
        user_obj = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            'message': '이메일 또는 비밀번호가 올바르지 않습니다.'
        }, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(username=user_obj.username, password=password)

    if user is None:
        return Response({
            'message': '이메일 또는 비밀번호가 올바르지 않습니다.'
        }, status=status.HTTP_400_BAD_REQUEST)

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        'message': '로그인되었습니다.',
        'token': token.key,
        'user': UserSerializer(user).data
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    try:
        request.user.auth_token.delete()
    except Token.DoesNotExist:
        pass

    return Response({
        'message': '로그아웃되었습니다.'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    serializer = UserSerializer(request.user)

    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def mypage(request):
    if request.method == 'GET':
        serializer = MyPageSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = MyPageUpdateSerializer(
        request.user,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        response_serializer = MyPageSerializer(request.user)

        return Response({
            'message': '프로필 정보가 수정되었습니다.',
            'user': response_serializer.data
        }, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    serializer = PasswordChangeSerializer(
        data=request.data,
        context={'request': request}
    )

    if serializer.is_valid():
        request.user.set_password(serializer.validated_data['new_password'])
        request.user.save()

        return Response({
            'message': '비밀번호가 변경되었습니다.'
        }, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    serializer = AccountDeleteSerializer(
        data=request.data,
        context={'request': request}
    )

    if serializer.is_valid():
        user = request.user
        user.delete()

        return Response({
            'message': '계정이 삭제되었습니다.'
        }, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
