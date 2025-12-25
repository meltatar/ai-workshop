from sqlmodel import SQLModel, Field
from typing import Optional, List
from datetime import datetime
from sqlalchemy import Column
from sqlalchemy.types import JSON


class Word(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    word: str
    definition: str
    example_sentence: str
    level: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Quiz(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    word_id: int = Field(foreign_key="word.id")
    question: str
    options: List[str] = Field(sa_column=Column(JSON))
