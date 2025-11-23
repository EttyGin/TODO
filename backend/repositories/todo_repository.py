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
        # Separate tags from todo data to handle them correctly
        todo_dict = todo_data.model_dump(exclude_unset=True, exclude={'tags'})
        tags_data = todo_data.tags if hasattr(todo_data, 'tags') else []
        
        # Create todo without tags first
        todo = Todo(**todo_dict)
        self.db.add(todo)
        self.db.flush()  # Flush to get the todo ID
        
        # Add tags if provided and they have IDs
        if tags_data:
            from models import Tag
            for tag_item in tags_data:
                # Handle both dict and Tag object formats
                if isinstance(tag_item, dict):
                    tag_id = tag_item.get('id')
                else:
                    tag_id = getattr(tag_item, 'id', None)
                
                if tag_id:
                    # Fetch the actual Tag object from DB
                    tag = self.db.query(Tag).filter(Tag.id == tag_id).first()
                    if tag and tag not in todo.tags:
                        todo.tags.append(tag)
        
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def update(self, todo_id: int, todo_data: TodoSchema):
        """Update an existing todo."""
        todo = self.get_by_id(todo_id)
        if not todo:
            return None

        # Handle tags separately if provided
        tags_data = getattr(todo_data, 'tags', None)
        todo_data_dict = todo_data.model_dump(exclude_unset=True, exclude={'tags'})

        # Update basic fields
        for key, value in todo_data_dict.items():
            setattr(todo, key, value)

        # Update tags if provided
        if tags_data is not None:
            from models import Tag
            # Clear existing tags
            todo.tags.clear()
            
            # Add new tags
            for tag_item in tags_data:
                # Handle both dict and Tag object formats
                if isinstance(tag_item, dict):
                    tag_id = tag_item.get('id')
                else:
                    tag_id = getattr(tag_item, 'id', None)
                
                if tag_id:
                    tag = self.db.query(Tag).filter(Tag.id == tag_id).first()
                    if tag and tag not in todo.tags:
                        todo.tags.append(tag)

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
