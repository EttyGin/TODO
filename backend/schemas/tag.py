"""
Tag schema definitions for API requests and responses.
"""
from pydantic import BaseModel, ConfigDict


class TagSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int | None = None
    name: str
    description: str | None = None


class TagDetailSchema(TagSchema):
    """Detailed tag schema with related todos."""
    todos: list = []
