from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional

# Input schema for creating a note
class Created_Notes(BaseModel):
    title: str
    content: str

# Input schema for updating a note (partial update)
class Updated_Notes(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

# Output schema for responses
class NoteOut(BaseModel):
    id: UUID
    title: str
    content: str
    created_at: datetime
    updated_at: datetime
