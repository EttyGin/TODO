"""
Example usage of the Tags API

This script demonstrates how to use the Tags API endpoints
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def example_create_tags():
    """Create example tags"""
    tags_data = [
        {"name": "urgent", "description": "Urgent tasks"},
        {"name": "work", "description": "Work related tasks"},
        {"name": "personal", "description": "Personal tasks"},
        {"name": "shopping", "description": "Shopping tasks"},
    ]
    
    created_tags = []
    for tag_data in tags_data:
        response = requests.post(f"{BASE_URL}/tags", json=tag_data)
        if response.status_code == 200:
            created_tags.append(response.json())
            print(f"✓ Created tag: {response.json()['name']}")
        else:
            print(f"✗ Failed to create tag: {tag_data['name']}")
    
    return created_tags


def example_get_tags():
    """Get all tags"""
    response = requests.get(f"{BASE_URL}/tags")
    if response.status_code == 200:
        tags = response.json()
        print(f"\nAvailable tags: {len(tags)}")
        for tag in tags:
            print(f"  - {tag['name']}: {tag.get('description', 'No description')}")
        return tags
    else:
        print("Failed to get tags")
        return []


def example_create_todo_with_tags():
    """Create a todo and add tags to it"""
    # Create a todo
    todo_data = {
        "title": "Complete project",
        "description": "Finish the Q4 project",
        "completed": False
    }
    
    response = requests.post(f"{BASE_URL}/todos", json=todo_data)
    if response.status_code != 200:
        print("Failed to create todo")
        return None
    
    todo = response.json()
    print(f"\n✓ Created todo: {todo['title']} (ID: {todo['id']})")
    
    # Get tags
    tags_response = requests.get(f"{BASE_URL}/tags")
    if tags_response.status_code == 200:
        tags = tags_response.json()
        
        # Add first 2 tags to the todo
        for tag in tags[:2]:
            tag_response = requests.post(f"{BASE_URL}/todos/{todo['id']}/tags/{tag['id']}")
            if tag_response.status_code == 200:
                print(f"✓ Added tag '{tag['name']}' to todo")
            else:
                print(f"✗ Failed to add tag '{tag['name']}' to todo")
    
    # Get updated todo with tags
    todo_response = requests.get(f"{BASE_URL}/todos/{todo['id']}")
    if todo_response.status_code == 200:
        updated_todo = todo_response.json()
        print(f"\nUpdated todo with tags:")
        print(json.dumps(updated_todo, indent=2))
    
    return todo


def example_remove_tag_from_todo():
    """Remove a tag from a todo"""
    # Get a todo
    todos_response = requests.get(f"{BASE_URL}/todos")
    if todos_response.status_code != 200:
        print("Failed to get todos")
        return
    
    todos = todos_response.json()
    if not todos:
        print("No todos found")
        return
    
    todo = todos[0]
    if not todo.get('tags'):
        print("First todo has no tags")
        return
    
    tag = todo['tags'][0]
    
    # Remove tag
    response = requests.delete(f"{BASE_URL}/todos/{todo['id']}/tags/{tag['id']}")
    if response.status_code == 200:
        print(f"\n✓ Removed tag '{tag['name']}' from todo '{todo['title']}'")
    else:
        print(f"✗ Failed to remove tag")


def main():
    """Run examples"""
    print("=== Tags API Examples ===\n")
    
    print("1. Creating tags...")
    example_create_tags()
    
    print("\n2. Getting all tags...")
    example_get_tags()
    
    print("\n3. Creating todo and adding tags...")
    example_create_todo_with_tags()
    
    print("\n4. Removing tag from todo...")
    example_remove_tag_from_todo()
    
    print("\n=== Examples completed ===")


if __name__ == "__main__":
    main()
