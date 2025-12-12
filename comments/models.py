from django.db import models
from django.contrib.auth.models import User
from articles.models import Article


class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments', verbose_name="מאמר")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name="מחבר")
    content = models.TextField(verbose_name="תוכן התגובה")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="תאריך יצירה")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="תאריך עדכון")
    class Meta:
        ordering = ['-created_at']
        verbose_name = "תגובה"
        verbose_name_plural = "תגובות"

    def __str__(self):
        return f"תגובה של {self.author.username} על {self.article.title}"
