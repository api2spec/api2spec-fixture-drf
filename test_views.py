"""
Integration tests for Django REST Framework fixture views.

Tests all endpoints including health checks, users CRUD, and posts.
"""
import pytest
from rest_framework import status
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    """Provide a DRF APIClient for testing."""
    return APIClient()


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    def test_health_returns_ok_status(self, api_client):
        """GET /health returns status ok with version."""
        response = api_client.get("/health")

        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "ok", "version": "0.1.0"}

    def test_ready_returns_ready_status(self, api_client):
        """GET /health/ready returns ready status with version."""
        response = api_client.get("/health/ready")

        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "ready", "version": "0.1.0"}


class TestUserListEndpoint:
    """Tests for /users list endpoint."""

    def test_get_users_returns_list(self, api_client):
        """GET /users returns a list of users."""
        response = api_client.get("/users")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert data[0] == {"id": 1, "name": "Alice", "email": "alice@example.com"}
        assert data[1] == {"id": 2, "name": "Bob", "email": "bob@example.com"}

    def test_create_user_success(self, api_client):
        """POST /users creates a new user and returns 201."""
        user_data = {"name": "Charlie", "email": "charlie@example.com"}

        response = api_client.post("/users", user_data, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["id"] == 1
        assert data["name"] == "Charlie"
        assert data["email"] == "charlie@example.com"

    def test_create_user_with_empty_body(self, api_client):
        """POST /users with empty body still returns 201 (fixture behavior)."""
        response = api_client.post("/users", {}, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["id"] == 1


class TestUserDetailEndpoint:
    """Tests for /users/<pk> detail endpoint."""

    def test_get_user_by_id(self, api_client):
        """GET /users/<pk> returns user details."""
        response = api_client.get("/users/42")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 42
        assert data["name"] == "Sample User"
        assert data["email"] == "user@example.com"

    def test_get_user_with_different_id(self, api_client):
        """GET /users/<pk> returns correct ID in response."""
        response = api_client.get("/users/50")

        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == 50

    def test_update_user(self, api_client):
        """PUT /users/<pk> updates and returns user."""
        user_data = {"name": "Updated Name", "email": "updated@example.com"}

        response = api_client.put("/users/5", user_data, format="json")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 5
        assert data["name"] == "Updated Name"
        assert data["email"] == "updated@example.com"

    def test_update_user_partial_data(self, api_client):
        """PUT /users/<pk> with partial data returns the provided fields."""
        user_data = {"name": "Only Name"}

        response = api_client.put("/users/10", user_data, format="json")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 10
        assert data["name"] == "Only Name"

    def test_delete_user(self, api_client):
        """DELETE /users/<pk> returns 204 No Content."""
        response = api_client.delete("/users/1")

        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert response.content == b""


class TestUserPostsEndpoint:
    """Tests for /users/<user_id>/posts endpoint."""

    def test_get_user_posts(self, api_client):
        """GET /users/<user_id>/posts returns posts for that user."""
        response = api_client.get("/users/7/posts")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["user_id"] == 7
        assert data[0]["title"] == "User Post"
        assert data[0]["body"] == "Content"

    def test_get_user_posts_different_user(self, api_client):
        """GET /users/<user_id>/posts returns correct user_id."""
        response = api_client.get("/users/99/posts")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data[0]["user_id"] == 99


class TestPostListEndpoint:
    """Tests for /posts list endpoint."""

    def test_get_posts_returns_list(self, api_client):
        """GET /posts returns a list of posts."""
        response = api_client.get("/posts")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert data[0] == {
            "id": 1,
            "user_id": 1,
            "title": "First Post",
            "body": "Hello world",
        }
        assert data[1] == {
            "id": 2,
            "user_id": 1,
            "title": "Second Post",
            "body": "Another post",
        }

    def test_create_post_success(self, api_client):
        """POST /posts creates a new post and returns 201."""
        post_data = {"user_id": 3, "title": "New Post", "body": "Post content"}

        response = api_client.post("/posts", post_data, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["id"] == 1
        assert data["user_id"] == 3
        assert data["title"] == "New Post"
        assert data["body"] == "Post content"

    def test_create_post_with_empty_body(self, api_client):
        """POST /posts with empty body still returns 201."""
        response = api_client.post("/posts", {}, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["id"] == 1


class TestPostDetailEndpoint:
    """Tests for /posts/<pk> detail endpoint."""

    def test_get_post_by_id(self, api_client):
        """GET /posts/<pk> returns post details."""
        response = api_client.get("/posts/15")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 15
        assert data["user_id"] == 1
        assert data["title"] == "Sample Post"
        assert data["body"] == "Post body"

    def test_get_post_with_different_id(self, api_client):
        """GET /posts/<pk> returns correct ID in response."""
        response = api_client.get("/posts/50")

        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == 50


class TestErrorCases:
    """Tests for error handling and edge cases."""

    def test_invalid_endpoint_returns_404(self, api_client):
        """Accessing non-existent endpoint returns 404."""
        response = api_client.get("/nonexistent")

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_method_not_allowed_on_health(self, api_client):
        """POST to health endpoint returns 405 Method Not Allowed."""
        response = api_client.post("/health", {}, format="json")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_method_not_allowed_on_ready(self, api_client):
        """POST to ready endpoint returns 405 Method Not Allowed."""
        response = api_client.post("/health/ready", {}, format="json")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_user_detail_patch_not_allowed(self, api_client):
        """PATCH to user detail returns 405 (not implemented)."""
        response = api_client.patch("/users/1", {"name": "Patched"}, format="json")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_post_detail_put_not_allowed(self, api_client):
        """PUT to post detail returns 405 (not implemented)."""
        response = api_client.put("/posts/1", {"title": "Updated"}, format="json")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_post_detail_delete_not_allowed(self, api_client):
        """DELETE to post detail returns 405 (not implemented)."""
        response = api_client.delete("/posts/1")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED

    def test_user_posts_post_not_allowed(self, api_client):
        """POST to user posts returns 405 (not implemented)."""
        response = api_client.post("/users/1/posts", {}, format="json")

        assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED


class TestNotFoundCases:
    """Tests for 404 handling when resources don't exist (ID > 100)."""

    def test_get_user_not_found(self, api_client):
        """GET /users/<pk> with ID > 100 returns 404."""
        response = api_client.get("/users/101")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "User not found"

    def test_get_user_not_found_large_id(self, api_client):
        """GET /users/<pk> with large ID returns 404."""
        response = api_client.get("/users/999")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "User not found"

    def test_update_user_not_found(self, api_client):
        """PUT /users/<pk> with ID > 100 returns 404."""
        user_data = {"name": "Updated Name", "email": "updated@example.com"}

        response = api_client.put("/users/101", user_data, format="json")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "User not found"

    def test_delete_user_not_found(self, api_client):
        """DELETE /users/<pk> with ID > 100 returns 404."""
        response = api_client.delete("/users/101")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "User not found"

    def test_get_user_posts_user_not_found(self, api_client):
        """GET /users/<user_id>/posts with user_id > 100 returns 404."""
        response = api_client.get("/users/101/posts")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "User not found"

    def test_get_post_not_found(self, api_client):
        """GET /posts/<pk> with ID > 100 returns 404."""
        response = api_client.get("/posts/101")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "Post not found"

    def test_get_post_not_found_large_id(self, api_client):
        """GET /posts/<pk> with large ID returns 404."""
        response = api_client.get("/posts/999")

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "Post not found"

    def test_user_boundary_id_100_valid(self, api_client):
        """GET /users/100 returns 200 (boundary case - still valid)."""
        response = api_client.get("/users/100")

        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == 100

    def test_post_boundary_id_100_valid(self, api_client):
        """GET /posts/100 returns 200 (boundary case - still valid)."""
        response = api_client.get("/posts/100")

        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == 100


class TestContentType:
    """Tests for content type handling."""

    def test_response_is_json(self, api_client):
        """Responses have application/json content type."""
        response = api_client.get("/health")

        assert response["Content-Type"] == "application/json"

    def test_post_with_json_content_type(self, api_client):
        """POST requests work with JSON content type."""
        response = api_client.post(
            "/users",
            '{"name": "Test", "email": "test@example.com"}',
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_201_CREATED
