from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

# --- Auth Serializers ---
class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name', 'avatar', 'bio')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return UserProfile.objects.create_user(**validated_data)

class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'avatar', 'is_official']

# --- Social Serializers ---
class FollowSerializer(serializers.ModelSerializer):
    follower = UserSimpleSerializer(read_only=True)
    following = UserSimpleSerializer(read_only=True)

    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following']

class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ['id', 'hashtag_name']

# --- Post Serializers ---
class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['id', 'file']

class PostLikeSerializer(serializers.ModelSerializer):
    user = UserSimpleSerializer(read_only=True)
    class Meta:
        model = PostLike
        fields = ['id', 'user', 'like']

class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = ['id', 'user', 'like']

class CommentSerializer(serializers.ModelSerializer):
    user = UserSimpleSerializer(read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'post', 'text', 'created_date', 'likes_count']

class PostListSerializer(serializers.ModelSerializer):
    owner = UserSimpleSerializer(read_only=True)
    content = PostContentSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'owner', 'content', 'description', 'likes_count', 'comments_count', 'created_date']

class PostDetailSerializer(serializers.ModelSerializer):
    owner = UserSimpleSerializer(read_only=True)
    content = PostContentSerializer(many=True, read_only=True)
    hashtags = HashtagSerializer(many=True, read_only=True)
    tagged_users = UserSimpleSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes = PostLikeSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = '__all__'

# --- Favorite Serializers ---
class FavoriteItemSerializer(serializers.ModelSerializer):
    post = PostListSerializer(read_only=True)
    post_id = serializers.PrimaryKeyRelatedField(queryset=Post.objects.all(), source='post', write_only=True)

    class Meta:
        model = FavoriteItem
        fields = ['id', 'post', 'post_id']

class FavoriteSerializer(serializers.ModelSerializer):
    items = FavoriteItemSerializer(many=True, read_only=True)
    class Meta:
        model = Favorite
        fields = ['id', 'user', 'items']