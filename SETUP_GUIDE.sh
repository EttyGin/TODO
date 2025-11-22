#!/usr/bin/env bash

# Tags Implementation - Quick Setup Guide

echo "🚀 TODO Application - Tags System Setup Guide"
echo "=============================================="
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}📋 SETUP STEPS:${NC}"
echo ""

echo -e "${YELLOW}1. Backend Setup${NC}"
echo "   cd backend"
echo "   python -m venv .venv"
echo "   source .venv/bin/activate"
echo "   pip install -e .[dev]"
echo ""

echo -e "${YELLOW}2. Database Migration${NC}"
echo "   cd backend"
echo "   alembic upgrade head"
echo ""

echo -e "${YELLOW}3. Start Backend${NC}"
echo "   cd backend"
echo "   uvicorn main:app --reload --port 8000"
echo ""

echo -e "${YELLOW}4. Frontend Setup (in another terminal)${NC}"
echo "   cd frontend"
echo "   npm install"
echo "   npm run dev"
echo ""

echo -e "${BLUE}📚 DOCUMENTATION:${NC}"
echo ""
echo "Backend:"
echo "  - backend/README.md"
echo "  - backend/TAGS_API.md"
echo "  - backend/TAGS_IMPLEMENTATION.md"
echo "  - backend/TAGS_HEBREW_SUMMARY.md"
echo ""
echo "Frontend:"
echo "  - frontend/TAGS_FRONTEND.md"
echo ""
echo "Project:"
echo "  - TAGS_COMPLETE_SUMMARY.md"
echo "  - DESCRIPTION.md"
echo ""

echo -e "${BLUE}🔌 API ENDPOINTS:${NC}"
echo ""
echo "Todos:"
echo "  GET    /todos"
echo "  GET    /todos/{id}"
echo "  POST   /todos"
echo "  PUT    /todos/{id}"
echo "  DELETE /todos/{id}"
echo ""
echo "Tags (NEW!):"
echo "  GET    /tags"
echo "  GET    /tags/{id}"
echo "  POST   /tags"
echo "  PUT    /tags/{id}"
echo "  DELETE /tags/{id}"
echo ""
echo "Todo-Tag Association:"
echo "  POST   /todos/{id}/tags/{tag_id}"
echo "  DELETE /todos/{id}/tags/{tag_id}"
echo ""

echo -e "${BLUE}📍 URLs:${NC}"
echo ""
echo "  Frontend:    http://localhost:5173"
echo "  Backend:     http://localhost:8000"
echo "  API Docs:    http://localhost:8000/docs"
echo "  ReDoc:       http://localhost:8000/redoc"
echo ""

echo -e "${GREEN}✨ Setup complete! Start with step 1 above.${NC}"
