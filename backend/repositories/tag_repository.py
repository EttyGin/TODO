"""
Repository layer for Tag model.
Handles database operations (CRUD) for Tag items.
"""

from sqlalchemy.orm import Session
from models import Tag
from schemas import TagSchema


class TagRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        """Return all tags."""
        return self.db.query(Tag).all()

    def get_by_id(self, tag_id: int):
        """Return a single tag by ID."""
        return self.db.query(Tag).filter(Tag.id == tag_id).first()

    def get_by_name(self, name: str):
        """Return a tag by name."""
        return self.db.query(Tag).filter(Tag.name == name).first()

    def create(self, tag_data: TagSchema):
        """Create a new tag."""
        # Check if tag already exists
        existing_tag = self.get_by_name(tag_data.name)
        if existing_tag:
            return existing_tag
        
        tag = Tag(**tag_data.model_dump(exclude_unset=True))
        self.db.add(tag)
        self.db.commit()
        self.db.refresh(tag)
        return tag

    def update(self, tag_id: int, tag_data: TagSchema):
        """Update an existing tag."""
        tag = self.get_by_id(tag_id)
        if not tag:
            return None

        for key, value in tag_data.model_dump(exclude_unset=True).items():
            setattr(tag, key, value)

        self.db.commit()
        self.db.refresh(tag)
        return tag

    def delete(self, tag_id: int):
        """Delete a tag by ID."""
        tag = self.get_by_id(tag_id)
        if not tag:
            return None
        self.db.delete(tag)
        self.db.commit()
        return tag