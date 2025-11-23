# תחביר חדש (Pydantic v2)
from pydantic import BaseModel, ConfigDict


class TagSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int | None = None
    name: str


class TodoSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int | None = None
    title: str
    description: str | None = None
    completed: bool = False
    tags: list[TagSchema] = []