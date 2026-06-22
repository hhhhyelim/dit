from rest_framework import serializers
from .models import CommunityCategory, Post, Comment


class CommunityCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CommunityCategory
        fields = (
            'id',
            'name',
            'slug',
            'order',
        )


class CommentSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    user_nickname = serializers.CharField(source='user.nickname', read_only=True)
    user_profile_image = serializers.CharField(source='user.profile.profile_image', read_only=True)

    class Meta:
        model = Comment
        fields = (
            'id',
            'content',
            'user_id',
            'user_nickname',
            'user_profile_image',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'id',
            'user_id',
            'user_nickname',
            'user_profile_image',
            'created_at',
            'updated_at',
        )


class PostListSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    user_nickname = serializers.CharField(source='user.nickname', read_only=True)
    user_profile_image = serializers.CharField(source='user.profile.profile_image', read_only=True)

    category_id = serializers.IntegerField(source='category.id', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_slug = serializers.CharField(source='category.slug', read_only=True)

    comment_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'content',
            'user_id',
            'user_nickname',
            'user_profile_image',
            'category_id',
            'category_name',
            'category_slug',
            'comment_count',
            'created_at',
            'updated_at',
        )


class PostDetailSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    user_nickname = serializers.CharField(source='user.nickname', read_only=True)
    user_profile_image = serializers.CharField(source='user.profile.profile_image', read_only=True)

    category_id = serializers.IntegerField(source='category.id', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_slug = serializers.CharField(source='category.slug', read_only=True)

    comments = CommentSerializer(many=True, read_only=True)
    comment_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'content',
            'user_id',
            'user_nickname',
            'user_profile_image',
            'category_id',
            'category_name',
            'category_slug',
            'comment_count',
            'comments',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'id',
            'user_id',
            'user_nickname',
            'user_profile_image',
            'category_id',
            'category_name',
            'category_slug',
            'comment_count',
            'comments',
            'created_at',
            'updated_at',
        )


class PostCreateSerializer(serializers.ModelSerializer):
    category_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'content',
            'category_id',
        )

    def validate_category_id(self, value):
        if not CommunityCategory.objects.filter(id=value).exists():
            raise serializers.ValidationError('존재하지 않는 카테고리입니다.')
        return value

    def create(self, validated_data):
        category_id = validated_data.pop('category_id')
        category = CommunityCategory.objects.get(id=category_id)

        post = Post.objects.create(
            category=category,
            **validated_data
        )

        return post


class PostUpdateSerializer(serializers.ModelSerializer):
    category_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = Post
        fields = (
            'title',
            'content',
            'category_id',
        )

    def validate_category_id(self, value):
        if not CommunityCategory.objects.filter(id=value).exists():
            raise serializers.ValidationError('존재하지 않는 카테고리입니다.')
        return value

    def update(self, instance, validated_data):
        category_id = validated_data.pop('category_id', None)

        if category_id is not None:
            instance.category = CommunityCategory.objects.get(id=category_id)

        if 'title' in validated_data:
            instance.title = validated_data['title']

        if 'content' in validated_data:
            instance.content = validated_data['content']

        instance.save()

        return instance


class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = (
            'id',
            'content',
        )