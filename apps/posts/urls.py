from django.urls import path
from apps.posts.views import PostListCreateView, PostDetailView, LikeToggleView, CommentCreateView

app_name = 'posts'

urlpatterns = [
    path('', PostListCreateView.as_view(), name='post-list'),
    path('<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('<int:pk>/like/', LikeToggleView.as_view(), name='post-like'),
    path('<int:pk>/comments/', CommentCreateView.as_view(), name='post-comment'),
]
