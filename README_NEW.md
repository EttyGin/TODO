# TODO Application - Full Stack

A complete TODO application with **Tasks** and **Tags** system, built with FastAPI (Backend) and React + TypeScript (Frontend).

## 🎯 Features

✅ **Todo Management**
- Create, read, update, delete todos
- Mark todos as completed
- Add descriptions to todos

✅ **Tags System** (NEW!)
- Create and manage tags
- Associate multiple tags with each todo
- View all tags on todo items
- Create new tags on the fly

✅ **Full Stack**
- Modern FastAPI backend
- React + TypeScript frontend
- PostgreSQL/SQLite database
- Alembic database migrations
- Comprehensive API documentation

---

## 📁 Project Structure

```
TODO/
├── backend/                    # FastAPI Backend
│   ├── models/                # SQLAlchemy ORM models
│   │   ├── todo.py           # Todo model
│   │   └── tag.py            # Tag model (NEW!)
│   ├── schemas/              # Pydantic schemas
│   ├── repositories/         # Data access layer
│   ├── services/             # Business logic layer
│   ├── routers/              # API endpoints
│   ├── core/                 # Config and DB setup
│   │   └── migrations/       # Alembic migrations
│   ├── tests/                # Unit tests
│   ├── main.py               # Application entry point
│   └── README.md             # Backend documentation
│
├── frontend/                  # React + TypeScript Frontend
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── TodoItem.tsx
│   │   │   ├── TodoList.tsx
│   │   │   ├── TodoForm.tsx
│   │   │   └── TagSelector.tsx  # (NEW!)
│   │   ├── hooks/            # Custom hooks
│   │   │   ├── useTodos.ts
│   │   │   └── useTags.ts    # (NEW!)
│   │   ├── services/         # API services
│   │   │   └── todoApi.ts    # (includes tagApi)
│   │   ├── types/            # TypeScript types
│   │   ├── App.tsx           # Root component
│   │   └── main.tsx          # Entry point
│   ├── index.html
│   ├── vite.config.ts
│   ├── package.json
│   └── README.md             # Frontend documentation
│
├── DESCRIPTION.md             # Project overview
├── TAGS_COMPLETE_SUMMARY.md  # Tags implementation summary
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL (or SQLite for development)

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .\.venv\Scripts\Activate

# Install dependencies
pip install -e .[dev]

# Set up environment variables
cp .env.example .env
# Edit .env and set DATABASE_URL

# Run migrations
alembic upgrade head

# Start server
uvicorn main:app --reload --port 8000
```

API Documentation: http://localhost:8000/docs

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

App: http://localhost:5173

---

## 📚 Documentation

### Backend
- **[README.md](./backend/README.md)** - Backend setup and features
- **[TAGS_API.md](./backend/TAGS_API.md)** - Complete API documentation
- **[TAGS_IMPLEMENTATION.md](./backend/TAGS_IMPLEMENTATION.md)** - Architecture details
- **[TAGS_HEBREW_SUMMARY.md](./backend/TAGS_HEBREW_SUMMARY.md)** - Hebrew summary

### Frontend
- **[TAGS_FRONTEND.md](./frontend/TAGS_FRONTEND.md)** - Frontend Tags integration

### Project
- **[DESCRIPTION.md](./DESCRIPTION.md)** - Detailed project structure
- **[TAGS_COMPLETE_SUMMARY.md](./TAGS_COMPLETE_SUMMARY.md)** - Complete implementation summary

---

## 🔌 API Endpoints

### Todos
```
GET    /todos              # Get all todos
GET    /todos/{id}         # Get specific todo
POST   /todos              # Create new todo
PUT    /todos/{id}         # Update todo
DELETE /todos/{id}         # Delete todo
```

### Todos with Tags
```
POST   /todos/{id}/tags/{tag_id}    # Add tag to todo
DELETE /todos/{id}/tags/{tag_id}    # Remove tag from todo
```

### Tags (NEW!)
```
GET    /tags               # Get all tags
GET    /tags/{id}          # Get specific tag
POST   /tags               # Create new tag
PUT    /tags/{id}          # Update tag
DELETE /tags/{id}          # Delete tag
```

---

## 📊 Database Schema

### tags table
```sql
CREATE TABLE tags (
  id INTEGER PRIMARY KEY,
  name VARCHAR UNIQUE NOT NULL,
  description VARCHAR
);
```

### todo_tag_association table (many-to-many)
```sql
CREATE TABLE todo_tag_association (
  todo_id INTEGER REFERENCES todos(id) ON DELETE CASCADE,
  tag_id INTEGER REFERENCES tags(id) ON DELETE CASCADE,
  PRIMARY KEY (todo_id, tag_id)
);
```

---

## 💡 Usage Example

### 1. Create Tags
```bash
curl -X POST http://localhost:8000/tags \
  -H "Content-Type: application/json" \
  -d '{"name": "urgent", "description": "Urgent tasks"}'

curl -X POST http://localhost:8000/tags \
  -H "Content-Type: application/json" \
  -d '{"name": "work", "description": "Work tasks"}'
```

### 2. Create Todo
```bash
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Complete report", "description": "Q4 report"}'
```

### 3. Add Tags to Todo
```bash
curl -X POST http://localhost:8000/todos/1/tags/1
curl -X POST http://localhost:8000/todos/1/tags/2
```

### 4. Get Todo with Tags
```bash
curl http://localhost:8000/todos/1
```

Response:
```json
{
  "id": 1,
  "title": "Complete report",
  "description": "Q4 report",
  "completed": false,
  "tags": [
    {"id": 1, "name": "urgent", "description": "Urgent tasks"},
    {"id": 2, "name": "work", "description": "Work tasks"}
  ]
}
```

---

## 🧪 Testing

### Backend Tests
```bash
cd backend

# Run all tests
pytest

# Run specific test file
pytest tests/test_tag_router.py -v

# Run with coverage
pytest --cov=.
```

### Frontend Tests
```bash
cd frontend

# Run tests
npm test

# Run with coverage
npm test -- --coverage
```

---

## 🏗️ Architecture

### Backend Layers
```
HTTP Request
    ↓
Router (routers/*.py)           ← Endpoints
    ↓
Service (services/*.py)          ← Business Logic
    ↓
Repository (repositories/*.py)   ← Data Access
    ↓
SQLAlchemy ORM
    ↓
Database (PostgreSQL/SQLite)
```

### Frontend Structure
```
Components (React)
    ↓
Hooks (useTodos, useTags)
    ↓
API Services (todoApi, tagApi)
    ↓
HTTP Requests
    ↓
Backend API
```

---

## 🔐 Technologies

### Backend
- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM for database
- **Pydantic** - Data validation
- **Alembic** - Database migrations
- **Pytest** - Testing framework
- **PostgreSQL** - Production database
- **SQLite** - Development database

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Mantine UI** - Component library
- **Axios** - HTTP client
- **React Hooks** - State management

---

## 🚨 Important Notes

1. **Database Migration Required**
   ```bash
   cd backend
   alembic upgrade head
   ```

2. **Backend Must Be Running**
   - Frontend makes API calls to backend
   - Ensure port 8000 is accessible

3. **CORS Configuration**
   - Enabled for localhost:5173 (development)
   - Configure in `backend/main.py` for production

4. **Environment Variables**
   - Create `.env` file in backend directory
   - Set `DATABASE_URL` variable

---

## 📝 Environment Setup

### Backend `.env` file
```env
DATABASE_URL=postgresql://user:password@localhost/todo_db
# or for SQLite:
DATABASE_URL=sqlite:///./todos.db
```

---

## 🤝 Contributing

1. Create a new branch for features
2. Follow the existing code structure
3. Add tests for new functionality
4. Update documentation

---

## 📞 Support & Documentation

- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)
- **Backend Readme**: [backend/README.md](./backend/README.md)
- **Frontend Readme**: [frontend/README.md](./frontend/README.md)

---

## 📅 Version

- **Version**: 0.1.0
- **Status**: Development
- **Tags Feature**: ✅ Complete

---

## 🎓 Learning Resources

### Understanding the Architecture

1. **Repository Pattern** - Data access abstraction
2. **Service Pattern** - Business logic encapsulation
3. **Router Pattern** - API endpoint management
4. **Many-to-Many Relationships** - Database design

### Key Files to Review

**Backend**:
- `models/tag.py` - Database schema
- `services/tag_service.py` - Business logic
- `routers/tag_router.py` - API endpoints
- `tests/test_tag_router.py` - Usage examples

**Frontend**:
- `components/TagSelector.tsx` - Tag UI component
- `hooks/useTags.ts` - Tag state management
- `services/todoApi.ts` - API communication

---

## 🎯 Next Steps

### Features to Add
- [ ] Tag filtering on frontend
- [ ] Tag color coding
- [ ] Tag search functionality
- [ ] Tag statistics/analytics
- [ ] Tag bulk operations
- [ ] Advanced sorting/filtering

### Infrastructure
- [ ] Docker support
- [ ] CI/CD pipeline
- [ ] Production deployment
- [ ] Performance optimization

---

## 📄 License

MIT

---

**מערכת TODO + Tags מוכנה לשימוש! ✨**

For detailed information, see the documentation files in the root and subdirectories.
