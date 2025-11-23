"""
Repository layer for Todo model.
Handles database operations (CRUD) for Todo items.
"""

from sqlalchemy.orm import Session, joinedload
from models import Todo
from schemas import TodoSchema


class TodoRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        """Return all todos with their tags eager loaded."""
        return self.db.query(Todo).options(joinedload(Todo.tags)).all()

    def get_by_id(self, todo_id: int):
        """Return a single todo by ID with tags eager loaded."""
        return self.db.query(Todo).options(joinedload(Todo.tags)).filter(Todo.id == todo_id).first()

    def create(self, todo_data: TodoSchema):
        """Create a new todo."""
        todo = Todo(**todo_data.model_dump(exclude_unset=True))
        
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def update(self, todo_id: int, todo_data: TodoSchema):
        """Update an existing todo."""
        todo = self.get_by_id(todo_id)
        if not todo:
            return None

        # Handle tags separately if provided
        if hasattr(todo_data, 'tags') and todo_data.tags is not None:
            tags = todo_data.tags
            todo_data_dict = todo_data.model_dump(exclude_unset=True, exclude={'tags'})
        else:
            todo_data_dict = todo_data.model_dump(exclude_unset=True)

        for key, value in todo_data_dict.items():
            setattr(todo, key, value)

        self.db.commit()
        self.db.refresh(todo)
        return todo

    def delete(self, todo_id: int):
        """Delete a todo by ID."""
        todo = self.get_by_id(todo_id)
        if not todo:
            return None
        self.db.delete(todo)
        self.db.commit()
        return todo

    def add_tag_to_todo(self, todo_id: int, tag):
        """Add a tag to a todo."""
        todo = self.get_by_id(todo_id)
        if not todo:
            return None
        if tag not in todo.tags:
            todo.tags.append(tag)
            self.db.commit()
            self.db.refresh(todo)
        return todo

    def remove_tag_from_todo(self, todo_id: int, tag_id: int):
        """Remove a tag from a todo."""
        todo = self.get_by_id(todo_id)
        if not todo:
            return None
        todo.tags = [tag for tag in todo.tags if tag.id != tag_id]
        self.db.commit()
        self.db.refresh(todo)
        return todo
