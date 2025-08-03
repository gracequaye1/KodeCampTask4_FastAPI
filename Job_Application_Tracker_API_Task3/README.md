
# Task 3: Application Submission API with FastAPI

## Objective

Create a simple API using FastAPI to:

* Submit applications
* View all applications
* Update the status of an application

---

## Folder Structure

```
Task3/
├── main.py              # FastAPI app file
├── applications.json    # Stores submitted applications
└── README.md            # Documentation
```

---

## How to Run

>  **No additional packages were installed manually.**

To run the API:

1. Make sure you're in the project directory (`Task3`).
2. Run the FastAPI server using this command:

```bash
uvicorn main:app --reload
```

3. Open your browser and go to:

```
http://127.0.0.1:8000/docs
```

You will see an interactive documentation page where you can test the API.

---

## API Endpoints

### 1. Submit Application

`POST /applications/submit`

**Example Request Body:**

```json
{
  "name": "Grace Quaye",
  "company": "Tech4gals",
  "position": "Marketing Analyst"
}
```

---

### 2. View All Applications

`GET /applications/`

Returns the list of all submitted applications.

---

### 3. Update Application Status

`PUT /applications/status/{applicant_name}`

**Example URL:**

```
/applications/status/Grace Quaye?status=approved
```

---

## Sample Data

Your `applications.json` file will contain data like:

```json
[
  {
    "name": "Grace Quaye",
    "company": "Tech4gals",
    "position": "Marketing Analyst",
    "status": "pending"
  }
]
```

---

## Notes

* Application data is stored in `applications.json`.
* The system matches applications by `name` to update their status.
* No database or external tools were used.
* No extra installations were required — everything ran with built-in or pre-available tools.

---

