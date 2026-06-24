from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import UserProfile


User = get_user_model()


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'email', 'nickname', 'password', 'password_confirm')

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({
                'password_confirm': '비밀번호가 일치하지 않습니다.'
            })
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')

        email = validated_data['email']

        user = User.objects.create_user(
            username=email,
            email=email,
            nickname=validated_data['nickname'],
            password=validated_data['password']
        )

        UserProfile.objects.create(user=user)

        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'nickname')


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = (
            'profile_image',
            'major',
            'desired_job',
            'skills',
            'bio',
            'created_at',
            'updated_at',
        )


class MyPageSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = (
            'id',
            'email',
            'nickname',
            'profile',
        )


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = (
            'profile_image',
            'major',
            'desired_job',
            'skills',
            'bio',
        )


class MyPageUpdateSerializer(serializers.ModelSerializer):
    profile = UserProfileUpdateSerializer(required=False)

    class Meta:
        model = User
        fields = (
            'nickname',
            'profile',
        )

    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', None)

        if 'nickname' in validated_data:
            instance.nickname = validated_data['nickname']
            instance.save()

        if profile_data is not None:
            profile, created = UserProfile.objects.get_or_create(user=instance)

            for key, value in profile_data.items():
                setattr(profile, key, value)

            profile.save()

        return instance


class PasswordChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    new_password_confirm = serializers.CharField(write_only=True)

    def validate_current_password(self, value):
        user = self.context['request'].user

        if not user.check_password(value):
            raise serializers.ValidationError('현재 비밀번호가 올바르지 않습니다.')

        return value

    def validate(self, data):
        if data['new_password'] != data['new_password_confirm']:
            raise serializers.ValidationError({
                'new_password_confirm': '새 비밀번호가 일치하지 않습니다.'
            })

        validate_password(data['new_password'], self.context['request'].user)

        return data


class AccountDeleteSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)

    def validate_current_password(self, value):
        user = self.context['request'].user

        if not user.check_password(value):
            raise serializers.ValidationError('현재 비밀번호가 올바르지 않습니다.')

        return value
