"""
Business logic layer for Todo operations.
Handles validation, repository calls, and error handling.
"""

from sqlalchemy.orm import Session
from repositories.todo_repository import TodoRepository
from repositories.tag_repository import TagRepository
from schemas.todo import TodoSchema


class TodoService:
    def __init__(self, db: Session):
        self.repo = TodoRepository(db)
        self.tag_repo = TagRepository(db)

    def get_all_todos(self):
        """Return all todos."""
        return self.repo.get_all()

    def get_todo_by_id(self, todo_id: int):
        """Return a todo by ID or raise error if missing."""
        todo = self.repo.get_by_id(todo_id)
        if not todo:
            raise ValueError(f"Todo with id {todo_id} not found")
        return todo

    def create_todo(self, todo_in: TodoSchema):
        """Create a new todo."""
        return self.repo.create(todo_in)

    def update_todo(self, todo_id: int, todo_in: TodoSchema):
        """Update an existing todo."""
        result = self.repo.update(todo_id, todo_in)
        if not result:
            raise ValueError(f"Todo with id {todo_id} not found")
        return result

    def delete_todo(self, todo_id: int):
        """Delete a todo."""
        result = self.repo.delete(todo_id)
        if not result:
            raise ValueError(f"Todo with id {todo_id} not found")
        return result

    def add_tag_to_todo(self, todo_id: int, tag_id: int):
        """Add a tag to a todo."""
        tag = self.tag_repo.get_by_id(tag_id)
        if not tag:
            raise ValueError(f"Tag with id {tag_id} not found")
        result = self.repo.add_tag_to_todo(todo_id, tag)
        if not result:
            raise ValueError(f"Todo with id {todo_id} not found")
        return result

    def remove_tag_from_todo(self, todo_id: int, tag_id: int):
        """Remove a tag from a todo."""
        result = self.repo.remove_tag_from_todo(todo_id, tag_id)
        if not result:
            raise ValueError(f"Todo with id {todo_id} not found")
        return result
