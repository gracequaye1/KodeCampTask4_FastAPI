
# Task5 Simple Contact API 

This FastAPI app is a simple contact management system. It allows users to add, retrieve, update, and delete contacts using both **path** and **query** parameters.

---

##  Features

- Add a new contact with name, phone, and email
- Get a contact by name (query parameter)
- Update a contact by name (path parameter)
- Delete a contact by name (path parameter)
- In-memory data storage (dictionary)
- Email validation using Pydantic's `EmailStr`
- Graceful error handling with proper HTTP responses

---

##  Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic with email support

Install dependencies:

```bash
pip install fastapi uvicorn pydantic[email]
````

---

##  How to Run

```bash
uvicorn main:app --reload
```

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
Use Swagger UI to test the API endpoints easily.

---

##  API Endpoints

| Method | Endpoint              | Description                   |
| ------ | --------------------- | ----------------------------- |
| POST   | `/contacts/`          | Add a new contact             |
| GET    | `/contacts/?name=Ama` | Get contact by name (query)   |
| PUT    | `/contacts/{name}`    | Update contact by name (path) |
| DELETE | `/contacts/{name}`    | Delete contact by name (path) |

###  Sample JSON Body for Adding/Updating

```json
{
  "name": "Ama",
  "phone": "0241234567",
  "email": "ama@gmail.com"
}
```

---

##  Project Structure

```
task5_contact_api/
├── main.py         # FastAPI app
├── README.md       # Project documentation
```

---



