from django.db import models
from django.contrib.auth.models import User


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="כותרת")
    content = models.TextField(verbose_name="תוכן")
    author_name = models.CharField(max_length=100, verbose_name="שם המחבר")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles', verbose_name="מחבר")
    tags = models.CharField(max_length=200, blank=True, help_text="תגיות מופרדות בפסיקים", verbose_name="תגיות")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="תאריך יצירה")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="תאריך עדכון")
    class Meta:
        ordering = ['-created_at']
        verbose_name = "מאמר"
        verbose_name_plural = "מאמרים"

    def __str__(self):
        return self.title

    def get_tags_list(self):
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []
