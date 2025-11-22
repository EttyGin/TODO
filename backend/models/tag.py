"""
Tag model definition.
Defines the SQLAlchemy ORM mapping for the Tag table.
"""
from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from core.db import Base

# Association table for many-to-many relationship between Todo and Tag
todo_tag_association = Table(
    'todo_tag_association',
    Base.metadata,
    Column('todo_id', Integer, ForeignKey('todos.id', ondelete='CASCADE'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id', ondelete='CASCADE'), primary_key=True)
)


class Tag(Base):
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True, index=True)
    description = Column(String, nullable=True)
    
    # Relationship back to Todo
    todos = relationship(
        "Todo",
        secondary=todo_tag_association,
        back_populates="tags"
    )
