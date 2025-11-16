from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
import uuid

app = FastAPI(title="Backend Transition - Day 1")

class HealthResponse(BaseModel):
    status: str
    time: datetime

@app.get("/", response_model=HealthResponse)
def root():
    return {"status": "Backend journey begins!", "time": datetime.utcnow()}

class NoteIn(BaseModel):
    title: str
    content: Optional[str] = None

class NoteOut(NoteIn):
    id: str
    created_at: datetime

notes_db: dict[str, dict] = {}

@app.post("/notes/", response_model=NoteOut)
def create_note(note: NoteIn):
    nid = str(uuid.uuid4())
    now = datetime.utcnow()
    note_obj = {"id": nid, "title": note.title, "content": note.content, "created_at": now}
    notes_db[nid] = note_obj
    return note_obj

@app.get("/notes/", response_model=List[NoteOut])
def list_notes():
    return list(notes_db.values())

@app.get("/notes/{note_id}", response_model=NoteOut)
def get_note(note_id: str):
    note = notes_db.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: str):
    if note_id in notes_db:
        del notes_db[note_id]
        return
    raise HTTPException(status_code=404, detail="Note not found")
