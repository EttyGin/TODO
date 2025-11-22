# Todo Backend API

FastAPI-based backend for TODO application with complete Tag support.

## Features

- ✅ Todo management (CRUD operations)
- ✅ Tags system (create, read, update, delete)
- ✅ Many-to-many relationship between Todos and Tags
- ✅ Database migrations with Alembic
- ✅ Comprehensive API documentation
- ✅ Unit tests

## Project Structure

```
backend/
├── models/           # SQLAlchemy ORM models
│   ├── todo.py       # Todo model
│   └── tag.py        # Tag model
├── schemas/          # Pydantic request/response schemas
├── repositories/     # Data access layer
├── services/         # Business logic layer
├── routers/          # API endpoints
├── core/             # Core configuration and database
│   ├── config.py
│   ├── db.py
│   └── migrations/   # Alembic migrations
├── tests/            # Unit tests
└── main.py           # Application entry point
```

## Installation

### Prerequisites
- Python 3.10+
- PostgreSQL (or SQLite for development)

### Setup

1. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
# or using uv:
uv sync
```

2. Set up environment variables (`.env`):
```bash
DATABASE_URL=postgresql://user:password@localhost/todo_db
```

3. Run migrations:
```bash
alembic upgrade head
```

4. Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

## API Endpoints

### Todos
- `GET /todos` - Get all todos
- `GET /todos/{id}` - Get specific todo
- `POST /todos` - Create new todo
- `PUT /todos/{id}` - Update todo
- `DELETE /todos/{id}` - Delete todo
- `POST /todos/{id}/tags/{tag_id}` - Add tag to todo
- `DELETE /todos/{id}/tags/{tag_id}` - Remove tag from todo

### Tags
- `GET /tags` - Get all tags
- `GET /tags/{id}` - Get specific tag
- `POST /tags` - Create new tag
- `PUT /tags/{id}` - Update tag
- `DELETE /tags/{id}` - Delete tag

## Documentation

- **API Documentation**: See [TAGS_API.md](./TAGS_API.md)
- **Implementation Details**: See [TAGS_IMPLEMENTATION.md](./TAGS_IMPLEMENTATION.md)
- **Hebrew Summary**: See [TAGS_HEBREW_SUMMARY.md](./TAGS_HEBREW_SUMMARY.md)
- **Usage Examples**: See [example_tags_usage.py](./example_tags_usage.py)

## Testing

Run all tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=.
```

Run specific test file:
```bash
pytest tests/test_tag_router.py -v
```

## Database

### Migrations

Create new migration:
```bash
alembic revision --autogenerate -m "description"
```

Apply migrations:
```bash
alembic upgrade head
```

Rollback migration:
```bash
alembic downgrade -1
```

## Architecture

### Layers

1. **Models** (SQLAlchemy ORM)
   - Define database schema
   - Handle relationships

2. **Schemas** (Pydantic)
   - Request/response validation
   - Type hints

3. **Repositories**
   - Database operations (CRUD)
   - Query logic

4. **Services**
   - Business logic
   - Validation
   - Error handling

5. **Routers**
   - API endpoints
   - HTTP request handling

## Key Features

### Tags System

- Create new tags or select from existing list
- Many-to-many relationship between todos and tags
- Automatic tag deduplication
- Full CRUD operations

### Example Workflow

```python
# Create tags
POST /tags {"name": "urgent", "description": "Urgent tasks"}
POST /tags {"name": "work", "description": "Work related"}

# Get all tags
GET /tags

# Create todo
POST /todos {"title": "Complete report", "description": "Q4 report"}

# Associate tags with todo
POST /todos/1/tags/1
POST /todos/1/tags/2

# Get todo with tags
GET /todos/1
# Returns: {
#   "id": 1,
#   "title": "Complete report",
#   "tags": [
#     {"id": 1, "name": "urgent", ...},
#     {"id": 2, "name": "work", ...}
#   ]
# }
```

## Technology Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Alembic** - Database migrations
- **Pydantic** - Data validation
- **PostgreSQL** - Database (production)
- **Pytest** - Testing
- **Uvicorn** - ASGI server

## Development

### Code Style
- Follow PEP 8
- Type hints for all functions
- Docstrings for public methods
- Comments in Hebrew for clarity

### Adding New Features

1. Create model in `models/`
2. Create schema in `schemas/`
3. Create repository in `repositories/`
4. Create service in `services/`
5. Create router in `routers/`
6. Add tests in `tests/`
7. Create migration if needed

## License

MIT
