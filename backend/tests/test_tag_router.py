"""
Tests for Tag API endpoints
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from main import app
from core.db import get_db
from conftest import TestingSessionLocal


client = TestClient(app)


def test_get_all_tags_empty(db: Session):
    """Test getting all tags when none exist"""
    response = client.get("/tags")
    assert response.status_code == 200
    assert response.json() == []


def test_create_tag(db: Session):
    """Test creating a new tag"""
    tag_data = {
        "name": "urgent",
        "description": "Urgent tasks"
    }
    response = client.post("/tags", json=tag_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "urgent"
    assert data["description"] == "Urgent tasks"
    assert data["id"] is not None


def test_create_duplicate_tag(db: Session):
    """Test creating a duplicate tag returns existing tag"""
    tag_data = {
        "name": "work",
        "description": "Work tasks"
    }
    
    # Create first tag
    response1 = client.post("/tags", json=tag_data)
    assert response1.status_code == 200
    tag1 = response1.json()
    
    # Create same tag again
    response2 = client.post("/tags", json=tag_data)
    assert response2.status_code == 200
    tag2 = response2.json()
    
    # Should return the same tag
    assert tag1["id"] == tag2["id"]
    assert tag1["name"] == tag2["name"]


def test_get_tag_by_id(db: Session):
    """Test getting a tag by ID"""
    # Create a tag
    tag_data = {"name": "shopping", "description": "Shopping list"}
    create_response = client.post("/tags", json=tag_data)
    tag = create_response.json()
    
    # Get the tag
    response = client.get(f"/tags/{tag['id']}")
    assert response.status_code == 200
    assert response.json()["name"] == "shopping"


def test_get_nonexistent_tag(db: Session):
    """Test getting a nonexistent tag"""
    response = client.get("/tags/9999")
    assert response.status_code == 404


def test_update_tag(db: Session):
    """Test updating a tag"""
    # Create a tag
    tag_data = {"name": "personal", "description": "Personal tasks"}
    create_response = client.post("/tags", json=tag_data)
    tag = create_response.json()
    
    # Update the tag
    updated_data = {"name": "personal", "description": "Updated personal tasks"}
    response = client.put(f"/tags/{tag['id']}", json=updated_data)
    assert response.status_code == 200
    assert response.json()["description"] == "Updated personal tasks"


def test_delete_tag(db: Session):
    """Test deleting a tag"""
    # Create a tag
    tag_data = {"name": "deleteme"}
    create_response = client.post("/tags", json=tag_data)
    tag = create_response.json()
    
    # Delete the tag
    response = client.delete(f"/tags/{tag['id']}")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    
    # Verify it's deleted
    get_response = client.get(f"/tags/{tag['id']}")
    assert get_response.status_code == 404


def test_add_tag_to_todo(db: Session):
    """Test adding a tag to a todo"""
    # Create a tag
    tag_data = {"name": "urgent"}
    tag_response = client.post("/tags", json=tag_data)
    tag = tag_response.json()
    
    # Create a todo
    todo_data = {"title": "Important task", "description": "Do this now"}
    todo_response = client.post("/todos", json=todo_data)
    todo = todo_response.json()
    
    # Add tag to todo
    response = client.post(f"/todos/{todo['id']}/tags/{tag['id']}")
    assert response.status_code == 200
    assert len(response.json()["tags"]) == 1
    assert response.json()["tags"][0]["name"] == "urgent"


def test_remove_tag_from_todo(db: Session):
    """Test removing a tag from a todo"""
    # Create tag and todo
    tag_response = client.post("/tags", json={"name": "work"})
    tag = tag_response.json()
    
    todo_response = client.post("/todos", json={"title": "Task", "description": "Test"})
    todo = todo_response.json()
    
    # Add tag to todo
    client.post(f"/todos/{todo['id']}/tags/{tag['id']}")
    
    # Remove tag from todo
    response = client.delete(f"/todos/{todo['id']}/tags/{tag['id']}")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    
    # Verify tag is removed
    todo_response = client.get(f"/todos/{todo['id']}")
    assert len(todo_response.json()["tags"]) == 0
