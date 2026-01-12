# api2spec-fixture-drf

A Django REST Framework fixture for api2spec testing.

## Setup

Install dependencies:

```bash
poetry install
```

Or with pip:

```bash
pip install -e .
```

## Running

Start the development server on port 8080:

```bash
python manage.py runserver 8080
```

## Endpoints

- `GET /health` - Health check
- `GET /health/ready` - Readiness check
- `GET /users` - List users
- `POST /users` - Create user
- `GET /users/<id>` - Get user by ID
- `PUT /users/<id>` - Update user
- `DELETE /users/<id>` - Delete user
- `GET /users/<id>/posts` - Get posts by user
- `GET /posts` - List posts
- `POST /posts` - Create post
- `GET /posts/<id>` - Get post by ID
