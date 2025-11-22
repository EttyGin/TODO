"""
Business logic layer for Tag operations.
Handles validation, repository calls, and error handling.
"""

from sqlalchemy.orm import Session
from repositories.tag_repository import TagRepository
from schemas.tag import TagSchema


class TagService:
    def __init__(self, db: Session):
        self.repo = TagRepository(db)

    def get_all_tags(self):
        """Return all tags."""
        return self.repo.get_all()

    def get_tag_by_id(self, tag_id: int):
        """Return a tag by ID or raise error if missing."""
        tag = self.repo.get_by_id(tag_id)
        if not tag:
            raise ValueError(f"Tag with id {tag_id} not found")
        return tag

    def get_tag_by_name(self, name: str):
        """Return a tag by name or raise error if missing."""
        tag = self.repo.get_by_name(name)
        if not tag:
            raise ValueError(f"Tag with name '{name}' not found")
        return tag

    def create_tag(self, tag_in: TagSchema):
        """Create a new tag or return existing one with same name."""
        return self.repo.create(tag_in)

    def update_tag(self, tag_id: int, tag_in: TagSchema):
        """Update an existing tag."""
        return self.repo.update(tag_id, tag_in)

    def delete_tag(self, tag_id: int):
        """Delete a tag."""
        return self.repo.delete(tag_id)
