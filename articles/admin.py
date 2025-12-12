from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author_name', 'author', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'content', 'author_name', 'tags')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('פרטי המאמר', {
            'fields': ('title', 'content', 'author_name', 'tags')
        }),
        ('מידע מערכת', {
            'fields': ('author', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
