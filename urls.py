from django.urls import path
from views import (
    health, ready,
    UserList, UserDetail, UserPosts,
    PostList, PostDetail,
)

urlpatterns = [
    path("health", health),
    path("health/ready", ready),
    path("users", UserList.as_view()),
    path("users/<int:pk>", UserDetail.as_view()),
    path("users/<int:user_id>/posts", UserPosts.as_view()),
    path("posts", PostList.as_view()),
    path("posts/<int:pk>", PostDetail.as_view()),
]
