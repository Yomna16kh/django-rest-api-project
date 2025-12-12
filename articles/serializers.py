from rest_framework import serializers
from .models import Article
from django.contrib.auth.models import User


class ArticleListSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)
    tags_list = serializers.SerializerMethodField()
    class Meta:
        model = Article
        fields = ('id', 'title', 'author_name', 'author_username', 'tags', 'tags_list', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

    def get_tags_list(self, obj):
        return obj.get_tags_list()


class ArticleDetailSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)
    tags_list = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    class Meta:
        model = Article
        fields = ('id', 'title', 'content', 'author_name', 'author', 'author_username', 
                  'tags', 'tags_list', 'comments_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'author', 'created_at', 'updated_at')

    def get_tags_list(self, obj):
        return obj.get_tags_list()

    def get_comments_count(self, obj):
        return obj.comments.count()

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)
