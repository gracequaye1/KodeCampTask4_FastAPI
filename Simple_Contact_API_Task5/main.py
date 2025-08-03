from fastapi import FastAPI, HTTPException, Query, Path
from pydantic import BaseModel, EmailStr
from typing import Dict

app = FastAPI(title="Simple Contact API")

# In-memory data store
contacts: Dict[str, Dict[str, str]] = {}

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to the Simple Contact API. Use /docs to explore available endpoints."
    }

# Contact model
class Contact(BaseModel):
    name: str
    phone: str
    email: EmailStr

@app.post("/contacts/")
def add_contact(contact: Contact):
    if contact.name in contacts:
        raise HTTPException(status_code=400, detail="Contact already exists.")
    contacts[contact.name] = {
        "phone": contact.phone,
        "email": contact.email
    }
    return {"message": "Contact added successfully."}

@app.get("/contacts/")
def get_contact_by_query(name: str = Query(..., description="Name of the contact to search")):
    if name in contacts:
        return {name: contacts[name]}
    raise HTTPException(status_code=404, detail="Contact not found.")

@app.put("/contacts/{name}")
def update_contact(
    name: str = Path(..., description="Name of the contact to update"),
    contact: Contact = None
):
    if name not in contacts:
        raise HTTPException(status_code=404, detail="Contact not found.")
    contacts[name] = {
        "phone": contact.phone,
        "email": contact.email
    }
    return {"message": "Contact updated successfully."}

@app.delete("/contacts/{name}")
def delete_contact(name: str):
    if name not in contacts:
        raise HTTPException(status_code=404, detail="Contact not found.")
    del contacts[name]
    return {"message": f"Contact '{name}' deleted successfully."}
