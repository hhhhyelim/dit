from django.core.paginator import Paginator
from django.db.models import Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status

from .models import CommunityCategory, Post, Comment
from .serializers import (
    CommunityCategorySerializer,
    PostListSerializer,
    PostDetailSerializer,
    PostCreateSerializer,
    PostUpdateSerializer,
    CommentSerializer,
    CommentCreateSerializer,
)


@api_view(['GET'])
@permission_classes([AllowAny])
def category_list(request):
    categories = CommunityCategory.objects.all()
    serializer = CommunityCategorySerializer(categories, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_list_create(request):
    if request.method == 'GET':
        category_slug = request.GET.get('category')
        search_query = request.GET.get('search', '').strip()
        page = int(request.GET.get('page', 1))
        page_size = int(request.GET.get('page_size', 5))

        posts = Post.objects.select_related('user', 'category').prefetch_related('comments')

        if category_slug and category_slug != 'all':
            posts = posts.filter(category__slug=category_slug)

        if search_query:
            posts = posts.filter(
                Q(title__icontains=search_query) |
                Q(content__icontains=search_query) |
                Q(user__nickname__icontains=search_query)
            )

        paginator = Paginator(posts, page_size)
        current_page = paginator.get_page(page)

        serializer = PostListSerializer(current_page.object_list, many=True)

        return Response({
            'count': paginator.count,
            'total_pages': paginator.num_pages,
            'current_page': current_page.number,
            'has_next': current_page.has_next(),
            'has_previous': current_page.has_previous(),
            'results': serializer.data,
        }, status=status.HTTP_200_OK)

    serializer = PostCreateSerializer(data=request.data)

    if serializer.is_valid():
        post = serializer.save(user=request.user)
        response_serializer = PostDetailSerializer(post)

        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_detail(request, post_pk):
    try:
        post = Post.objects.select_related('user', 'category').prefetch_related('comments').get(pk=post_pk)
    except Post.DoesNotExist:
        return Response(
            {'message': '게시글을 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = PostDetailSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if post.user != request.user:
        return Response(
            {'message': '작성자만 수정하거나 삭제할 수 있습니다.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if request.method == 'PATCH':
        serializer = PostUpdateSerializer(
            post,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            updated_post = serializer.save()
            response_serializer = PostDetailSerializer(updated_post)

            return Response(response_serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    post.delete()

    return Response(
        {'message': '게시글이 삭제되었습니다.'},
        status=status.HTTP_204_NO_CONTENT
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def comment_create(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Post.DoesNotExist:
        return Response(
            {'message': '게시글을 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = CommentCreateSerializer(data=request.data)

    if serializer.is_valid():
        comment = serializer.save(
            post=post,
            user=request.user
        )

        response_serializer = CommentSerializer(comment)

        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def comment_delete(request, comment_pk):
    try:
        comment = Comment.objects.get(pk=comment_pk)
    except Comment.DoesNotExist:
        return Response(
            {'message': '댓글을 찾을 수 없습니다.'},
            status=status.HTTP_404_NOT_FOUND
        )

    if comment.user != request.user:
        return Response(
            {'message': '작성자만 삭제할 수 있습니다.'},
            status=status.HTTP_403_FORBIDDEN
        )

    comment.delete()

    return Response(
        {'message': '댓글이 삭제되었습니다.'},
        status=status.HTTP_204_NO_CONTENT
    )