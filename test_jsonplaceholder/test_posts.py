# test_posts.py
import pytest
import requests

from schemas.post_schema import PostSchemaValidator


@pytest.mark.get
def test_get_all_posts(base_url, session):
    """Test retrieving all posts"""
    response = session.get(f"{base_url}/posts")
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    posts = response.json()
    assert isinstance(posts, list), "Response should be a list"
    assert len(posts) > 0, "Posts list should not be empty"
    
    first_post = posts[0]
    assert "userId" in first_post
    assert "id" in first_post
    assert "title" in first_post
    assert "body" in first_post
    assert PostSchemaValidator.is_valid(first_post), "First post does not match schema"


@pytest.mark.get
def test_get_single_post(base_url, session):
    """Test retrieving a single post by ID"""
    post_id = 1
    response = session.get(f"{base_url}/posts/{post_id}")
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    post = response.json()
    assert post["id"] == post_id
    assert "title" in post and "body" in post
    
    assert PostSchemaValidator.is_valid(post), "Single post does not match schema"


@pytest.mark.create
def test_create_post(base_url, session):
    """Test creating a new post"""
    payload = {
        "userId": 1,
        "title": "Test Title",
        "body": "Test Body"
    }
    response = session.post(f"{base_url}/posts", json=payload)
    
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    
    created_post = response.json()
    assert created_post["title"] == payload["title"]
    assert created_post["body"] == payload["body"]
    assert created_post["userId"] == payload["userId"]
    
    assert PostSchemaValidator.is_valid(created_post), "Created post does not match schema"