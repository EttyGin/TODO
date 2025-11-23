"""
Todo API routes.
Defines all endpoints related to Todo management.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.db import get_db
from schemas.todo import TodoSchema
from services import TodoService

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("/", response_model=list[TodoSchema])
def get_todos(db: Session = Depends(get_db)):
    """Get all todos."""
    return TodoService(db).get_all_todos()


@router.get("/{todo_id}", response_model=TodoSchema)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    """Get a todo by its ID."""
    try:
        return TodoService(db).get_todo_by_id(todo_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", response_model=TodoSchema)
def create_todo(todo: TodoSchema, db: Session = Depends(get_db)):
    """Create a new todo."""
    return TodoService(db).create_todo(todo)


@router.put("/{todo_id}", response_model=TodoSchema)
def update_todo(todo_id: int, todo: TodoSchema, db: Session = Depends(get_db)):
    """Update an existing todo."""
    try:
        return TodoService(db).update_todo(todo_id, todo)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """Delete a todo by its ID."""
    try:
        TodoService(db).delete_todo(todo_id)
        return {"ok": True}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/{todo_id}/tags/{tag_id}", response_model=TodoSchema)
def add_tag_to_todo(todo_id: int, tag_id: int, db: Session = Depends(get_db)):
    """Add a tag to a todo."""
    try:
        return TodoService(db).add_tag_to_todo(todo_id, tag_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{todo_id}/tags/{tag_id}")
def remove_tag_from_todo(todo_id: int, tag_id: int, db: Session = Depends(get_db)):
    """Remove a tag from a todo."""
    try:
        TodoService(db).remove_tag_from_todo(todo_id, tag_id)
        return {"ok": True}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
