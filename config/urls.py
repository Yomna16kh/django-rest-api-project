from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication
    path('api/', include('authentication.urls')),

    # Articles endpoints
    path('api/articles/', include('articles.urls')),

    # Comments endpoints (תחת כתבות)
    path('api/articles/', include('comments.urls')),
]
