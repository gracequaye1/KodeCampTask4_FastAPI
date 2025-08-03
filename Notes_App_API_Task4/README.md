
# Task4: FastAPI Notes API

This is a simple Notes API built with **FastAPI** that lets you create, read, update, and delete notes using HTTP endpoints.

##  Features

- **POST /notes/** — Create a new note
- **GET /notes/{title}** — Read a note by title
- **POST /notes/{title}** — Update a note
- **DELETE /notes/{title}** — Delete a note by title

---

## Requirements

- Python 3.7+
- FastAPI
- Uvicorn

Install dependencies:

```bash
pip install fastapi uvicorn
````

---

##  How to Run

Start the server with:

```bash
uvicorn main:app --reload
```

> This assumes your main FastAPI code is in a file called `main.py`.

---

##  API Endpoints

###  Create a Note

**POST** `/notes/?title=note-title`

**Body**:

```json
{
  "content": "This is the note content"
}
```

---

###  Read a Note

**GET** `/notes/{title}`

Returns the note with the specified title.

---

###  Update a Note

**POST** `/notes/{title}`

**Body**:

```json
{
  "content": "Updated note content"
}
```

---

###  Delete a Note

**DELETE** `/notes/{title}`

Deletes the note with the specified title.

---

##  Interactive API Docs

Once the server is running, go to:

* Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---





