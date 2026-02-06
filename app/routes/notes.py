from fastapi import APIRouter
from typing import List
from uuid import UUID

from app.services.notes import create_note, get_note, update_note, delete_note, list_notes
from app.schemas.notes import Created_Notes, Updated_Notes, NoteOut

router = APIRouter(
    prefix="/notes",
    tags=["notes"]
)

# Create a note
@router.post("/", response_model=NoteOut)
def create_note_endpoint(note: Created_Notes):
    return create_note(note)

# Get single note
@router.get("/{note_id}", response_model=NoteOut)
def get_note_endpoint(note_id: UUID):
    return get_note(note_id)

# Update note
@router.put("/{note_id}", response_model=NoteOut)
def update_note_endpoint(note_id: UUID, note: Updated_Notes):
    return update_note(note_id, note)

# Delete note
@router.delete("/{note_id}", response_model=dict)
def delete_note_endpoint(note_id: UUID):
    return delete_note(note_id)

# List all notes
@router.get("/", response_model=List[NoteOut])
def list_notes_endpoint():
    return list_notes()
