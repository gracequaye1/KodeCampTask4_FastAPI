from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI()

NOTES_DIR = "notes"

# Create notes folder if it doesn't exist
if not os.path.exists(NOTES_DIR):
    os.makedirs(NOTES_DIR)

class Note(BaseModel):
    content: str

# Root route
@app.get("/")
def read_root():
    return {"message": "Welcome to the Notes API"}

# Create a note
@app.post("/notes/")
def create_note(title: str, note: Note):
    filename = os.path.join(NOTES_DIR, f"{title}.txt")
    if os.path.exists(filename):
        raise HTTPException(status_code=400, detail="Note already exists")
    with open(filename, "w") as f:
        f.write(note.content)
    return {"message": f"Note '{title}' created."}

# Read a note
@app.get("/notes/{title}")
def read_note(title: str):
    filename = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filename):
        raise HTTPException(status_code=404, detail="Note not found")
    with open(filename, "r") as f:
        content = f.read()
    return {"title": title, "content": content}

# Update a note
@app.put("/notes/{title}")
def update_note(title: str, note: Note):
    filename = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filename):
        raise HTTPException(status_code=404, detail="Note not found")
    with open(filename, "w") as f:
        f.write(note.content)
    return {"message": f"Note '{title}' updated."}

# Delete a note
@app.delete("/notes/{title}")
def delete_note(title: str):
    filename = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filename):
        raise HTTPException(status_code=404, detail="Note not found")
    os.remove(filename)
    return {"message": f"Note '{title}' deleted."}
