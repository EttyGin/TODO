# Tags API Documentation

## Overview
The Tags API provides endpoints to manage task tags. Tags can be created, retrieved, updated, and deleted. Each Todo item can be associated with multiple tags.

## Endpoints

### Get All Tags
```
GET /tags
```
Retrieve a list of all available tags.

**Response:**
```json
[
  {
    "id": 1,
    "name": "urgent",
    "description": "Urgent tasks"
  },
  {
    "id": 2,
    "name": "work",
    "description": "Work related tasks"
  }
]
```

### Get Tag by ID
```
GET /tags/{tag_id}
```
Retrieve a specific tag by its ID.

**Parameters:**
- `tag_id` (integer): The ID of the tag

**Response:**
```json
{
  "id": 1,
  "name": "urgent",
  "description": "Urgent tasks"
}
```

### Create New Tag
```
POST /tags
```
Create a new tag. If a tag with the same name already exists, it returns the existing tag.

**Request Body:**
```json
{
  "name": "urgent",
  "description": "Urgent tasks"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "urgent",
  "description": "Urgent tasks"
}
```

### Update Tag
```
PUT /tags/{tag_id}
```
Update an existing tag.

**Parameters:**
- `tag_id` (integer): The ID of the tag

**Request Body:**
```json
{
  "name": "urgent",
  "description": "Updated description"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "urgent",
  "description": "Updated description"
}
```

### Delete Tag
```
DELETE /tags/{tag_id}
```
Delete a tag by its ID.

**Parameters:**
- `tag_id` (integer): The ID of the tag

**Response:**
```json
{
  "ok": true
}
```

## Todo-Tag Association Endpoints

### Add Tag to Todo
```
POST /todos/{todo_id}/tags/{tag_id}
```
Associate a tag with a todo item.

**Parameters:**
- `todo_id` (integer): The ID of the todo
- `tag_id` (integer): The ID of the tag

**Response:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Buy milk and bread",
  "completed": false,
  "tags": [
    {
      "id": 1,
      "name": "urgent",
      "description": "Urgent tasks"
    }
  ]
}
```

### Remove Tag from Todo
```
DELETE /todos/{todo_id}/tags/{tag_id}
```
Remove a tag association from a todo item.

**Parameters:**
- `todo_id` (integer): The ID of the todo
- `tag_id` (integer): The ID of the tag

**Response:**
```json
{
  "ok": true
}
```

## Data Models

### Tag Schema
```json
{
  "id": integer (optional on creation),
  "name": string (required),
  "description": string (optional)
}
```

### Todo with Tags
```json
{
  "id": integer,
  "title": string,
  "description": string (optional),
  "completed": boolean,
  "tags": [
    {
      "id": integer,
      "name": string,
      "description": string (optional)
    }
  ]
}
```

## Usage Examples

### Example 1: Create Tags and Associate with Todo
```bash
# Create a new tag
curl -X POST http://localhost:8000/tags \
  -H "Content-Type: application/json" \
  -d '{"name": "urgent", "description": "Urgent tasks"}'

# Create another tag
curl -X POST http://localhost:8000/tags \
  -H "Content-Type: application/json" \
  -d '{"name": "work", "description": "Work related"}'

# Create a todo
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Complete report", "description": "Finish the Q4 report"}'

# Add first tag to todo
curl -X POST http://localhost:8000/todos/1/tags/1

# Add second tag to todo
curl -X POST http://localhost:8000/todos/1/tags/2

# Get the todo with all its tags
curl http://localhost:8000/todos/1
```

### Example 2: List All Tags
```bash
curl http://localhost:8000/tags
```

### Example 3: Update a Tag
```bash
curl -X PUT http://localhost:8000/tags/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "urgent", "description": "Very urgent tasks"}'
```

### Example 4: Remove Tag from Todo
```bash
curl -X DELETE http://localhost:8000/todos/1/tags/1
```
