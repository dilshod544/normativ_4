# posts/urls.py
from django.urls import path
from .views import PostDetailApiView,PostListCreateApi

urlpatterns = [
    path('posts/', PostListCreateApi.as_view(), name='post-list'),
    path('posts/<int:pk>/', PostDetailApiView.as_view(), name='post-detail'),
]