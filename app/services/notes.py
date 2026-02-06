from app.schemas.notes import Created_Notes, Updated_Notes
from datetime import datetime
from fastapi import HTTPException
from uuid import uuid4, UUID
from app.storage.notes import DB_Notes
from typing import List, Dict


# <-----------------------Post----------------->

def create_note(note: Created_Notes) -> Dict:
    """Create a new note"""

    for stored_note in DB_Notes:
        if stored_note["title"].lower() == note.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Note with this title already exists"
            )

    new_note = {
        "id": uuid4(),
        "title": note.title,
        "content": note.content,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

    DB_Notes.append(new_note)
    return new_note


# <-----------------------Get----------------->

def get_note(note_id: UUID) -> Dict:
    """Get a note by ID"""
    for note in DB_Notes:
        if note["id"] == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")


# <-----------------------update----------------->

def update_note(note_id: UUID, note: Updated_Notes) -> Dict:
    for existing_note in DB_Notes:
        if existing_note["id"] == note_id:
            if note.title is not None:
                existing_note["title"] = note.title
            if note.content is not None:
                existing_note["content"] = note.content
            existing_note["updated_at"] = datetime.utcnow()
            return existing_note
    raise HTTPException(status_code=404, detail="Note not found")


# <-----------------------Delete----------------->

def delete_note(note_id: UUID) -> Dict:
    """Delete a note by ID"""
    for index, note in enumerate(DB_Notes):
        if note["id"] == note_id:
            del DB_Notes[index]
            return {"detail": "Note deleted successfully"}
    raise HTTPException(status_code=404, detail="Note not found")

def list_notes() -> List[Dict]:
    """Return all notes"""
    return DB_Notes
