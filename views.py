from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView


# Simulated "not found" threshold for fixture API
MAX_VALID_ID = 100


@api_view(["GET"])
def health(request):
    return Response({"status": "ok", "version": "0.1.0"})


@api_view(["GET"])
def ready(request):
    return Response({"status": "ready", "version": "0.1.0"})


class UserList(APIView):
    def get(self, request):
        users = [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
        ]
        return Response(users)

    def post(self, request):
        user = request.data.copy()
        user["id"] = 1
        return Response(user, status=status.HTTP_201_CREATED)


class UserDetail(APIView):
    def get(self, request, pk):
        if pk > MAX_VALID_ID:
            raise NotFound(detail="User not found")
        return Response({"id": pk, "name": "Sample User", "email": "user@example.com"})

    def put(self, request, pk):
        if pk > MAX_VALID_ID:
            raise NotFound(detail="User not found")
        user = request.data.copy()
        user["id"] = pk
        return Response(user)

    def delete(self, request, pk):
        if pk > MAX_VALID_ID:
            raise NotFound(detail="User not found")
        return Response(status=status.HTTP_204_NO_CONTENT)


class UserPosts(APIView):
    def get(self, request, user_id):
        if user_id > MAX_VALID_ID:
            raise NotFound(detail="User not found")
        posts = [{"id": 1, "user_id": user_id, "title": "User Post", "body": "Content"}]
        return Response(posts)


class PostList(APIView):
    def get(self, request):
        posts = [
            {"id": 1, "user_id": 1, "title": "First Post", "body": "Hello world"},
            {"id": 2, "user_id": 1, "title": "Second Post", "body": "Another post"},
        ]
        return Response(posts)

    def post(self, request):
        post = request.data.copy()
        post["id"] = 1
        return Response(post, status=status.HTTP_201_CREATED)


class PostDetail(APIView):
    def get(self, request, pk):
        if pk > MAX_VALID_ID:
            raise NotFound(detail="Post not found")
        return Response({"id": pk, "user_id": 1, "title": "Sample Post", "body": "Post body"})
