Project summary and brief explanations

Backend (backend/)

- core/config.py: Configuration and environment settings
- core/db.py: SQLAlchemy engine, session and Base
- core/migrations/: Alembic database migrations
  
- models/todo.py: ORM model `Todo` with many-to-many relationship to Tags
- models/tag.py: ORM model `Tag` with many-to-many relationship to Todos

- schemas/todo.py: Pydantic schemas for validation/serialization, includes embedded TagSchema
- schemas/tag.py: Pydantic schemas for Tag API

- repositories/todo_repository.py: CRUD operations for Todos, including tag management
- repositories/tag_repository.py: CRUD operations for Tags

- services/todo_service.py: Business logic for Todos, delegates to repositories
- services/tag_service.py: Business logic for Tags, delegates to repositories

- routers/todo_router.py: FastAPI router for Todo endpoints, including tag association endpoints
- routers/tag_router.py: FastAPI router for Tag endpoints (CRUD)

- tests/: Unit tests for routes and functionality
  - conftest.py: Pytest configuration with test database fixtures
  - test_todo_router.py: Tests for Todo endpoints
  - test_tag_router.py: Tests for Tag endpoints

- main.py: FastAPI app instance, registers routers, includes CORS middleware

- TAGS_API.md: Detailed Tags API documentation
- TAGS_IMPLEMENTATION.md: Tags implementation details and architecture
- TAGS_HEBREW_SUMMARY.md: Hebrew summary of Tags system

Frontend (frontend/)

- package.json / tsconfig.json: Vite + TypeScript setup
- index.html: App root and Vite entry
- src/main.tsx: React entry point
- src/App.tsx: Top-level layout
- src/components/: Reusable React components
  - TodoForm.tsx: Form for creating/editing todos
  - TodoItem.tsx: Individual todo display with actions
  - TodoList.tsx: List of todos
- src/hooks/useTodos.ts: Custom hook for todo state management
- src/services/todoApi.ts: API client for backend communication
- src/types/todo.ts: TypeScript types and interfaces
- src/config/api.ts: API configuration

Run instructions

- Backend: 
  cd backend
  python -m venv .venv
  source .venv/bin/activate  # on Windows: .\.venv\Scripts\Activate
  pip install -e .[dev]  # or: pip install -r requirements.txt
  alembic upgrade head  # Run migrations
  uvicorn main:app --reload --port 8000

- Frontend: 
  cd frontend
  npm install
  npm run dev  # runs at http://localhost:5173

Notes

- Backend uses SQLAlchemy ORM with PostgreSQL (or SQLite for development)
- Database is managed with Alembic for migrations
- API base URL: http://localhost:8000
- CORS is enabled for local development (localhost:5173)
- Todos have many-to-many relationship with Tags
- Each Tag can be associated with multiple Todos

Backend Features

✅ Complete CRUD operations for Todos and Tags
✅ Many-to-many relationship between Todos and Tags
✅ Layered architecture (Repository → Service → Router)
✅ Pydantic schema validation
✅ Database migrations with Alembic
✅ Comprehensive error handling
✅ Unit tests with pytest
✅ Automatic API documentation at /docs

Tags API Endpoints

GET /tags - Get all tags
POST /tags - Create new tag
GET /tags/{id} - Get specific tag
PUT /tags/{id} - Update tag
DELETE /tags/{id} - Delete tag

POST /todos/{todo_id}/tags/{tag_id} - Add tag to todo
DELETE /todos/{todo_id}/tags/{tag_id} - Remove tag from todo

Example: Creating a todo with tags

1. Create tags:
   POST /tags {"name": "urgent", "description": "Urgent tasks"}
   POST /tags {"name": "work", "description": "Work related"}

2. Create todo:
   POST /todos {"title": "Complete report", "description": "Q4 report"}

3. Add tags to todo:
   POST /todos/1/tags/1
   POST /todos/1/tags/2

4. Get todo with tags:
   GET /todos/1

Next steps (optional)

- Add tag filtering to frontend (filter todos by tags)
- Add tag selection UI in todo creation form
- Add tag recommendations based on todo title
- Implement tag search functionality
