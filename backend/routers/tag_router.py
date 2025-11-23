"""
Tag API routes.
Defines all endpoints related to Tag management.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.db import get_db
from schemas.tag import TagSchema, TagDetailSchema
from services import TagService

router = APIRouter(prefix="/tags", tags=["tags"])


@router.get("/")
def get_all_tags(db: Session = Depends(get_db)):
    """Get all available tags."""
    return TagService(db).get_all_tags()


@router.get("/{tag_id}")
def get_tag(tag_id: int, db: Session = Depends(get_db)):
    """Get a tag by its ID."""
    try:
        return TagService(db).get_tag_by_id(tag_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/")
def create_tag(tag: TagSchema, db: Session = Depends(get_db)):
    """Create a new tag or return existing one with same name."""
    return TagService(db).create_tag(tag)


@router.put("/{tag_id}")
def update_tag(tag_id: int, tag: TagSchema, db: Session = Depends(get_db)):
    """Update an existing tag."""
    updated = TagService(db).update_tag(tag_id, tag)
    if not updated:
        raise HTTPException(status_code=404, detail="Tag not found")
    return updated


@router.delete("/{tag_id}")
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    """Delete a tag by its ID."""
    deleted = TagService(db).delete_tag(tag_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Tag not found")
    return {"ok": True}