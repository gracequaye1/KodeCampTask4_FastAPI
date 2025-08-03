

# Kodecamp FastAPI  (Tasks 1–5)

This repository contains a collection of FastAPI-based  APIs designed to help you learn how to build, structure, and test RESTful APIs with proper data handling and error management. Each task demonstrates different features and components in API development.

---

##  Task 1: Student Result Management API

###  Goal

Create an API that manages student scores and computes grades.

###  Features

* Student class: `name`, `subject_scores`, `average`, `grade`
* Compute average score and assign grade based on it
* Persist data to `students.json`
* Error handling with `try-except`

###  Endpoints

| Method | Endpoint           | Description             |
| ------ | ------------------ | ----------------------- |
| POST   | `/students/`       | Add a new student       |
| GET    | `/students/{name}` | Get a student’s details |
| GET    | `/students/`       | Get all students        |

###  Tools

* FastAPI
* JSON file storage
* Git version control

---

##  Task 2: Mini Shopping API with Cart

###  Goal

Build a shopping API that lets users browse products, add to a cart, and checkout.

###  Features

* Product class: `id`, `name`, `price`
* Cart logic handled in `cart.py`
* Round totals using `math` module
* Cart stored in JSON

###  Endpoints

| Method | Endpoint                       | Description                  |
| ------ | ------------------------------ | ---------------------------- |
| GET    | `/products/`                   | List all products            |
| POST   | `/cart/add?product_id=1&qty=2` | Add product to cart          |
| GET    | `/cart/checkout`               | View total and checkout cart |

###  Tools

* FastAPI
* JSON file storage
* Git & GitHub

---

##  Task 3: Job Application Tracker API

###  Goal

Build an API to track and search job applications.

###  Features

* `JobApplication` class: `name`, `company`, `position`, `status`
* Save and load from `applications.json`
* File handling logic in `file_handler.py`
* Search applications by status

###  Endpoints

| Method | Endpoint                              | Description                   |
| ------ | ------------------------------------- | ----------------------------- |
| POST   | `/applications/`                      | Add new job application       |
| GET    | `/applications/`                      | List all applications         |
| GET    | `/applications/search?status=pending` | Search applications by status |

###  Tools

* FastAPI
* JSON file storage
* Custom file handling module
* `try-except` for error handling

---

##  Task 4: Notes App API (File System Support)

###  Goal

Create a notes app that stores each note as a text file.

###  Features

* Notes saved as individual `.txt` files
* File operations using `os` module
* Safe error handling

###  Endpoints

| Method | Endpoint         | Description          |
| ------ | ---------------- | -------------------- |
| POST   | `/notes/`        | Create a new note    |
| GET    | `/notes/{title}` | Read a specific note |
| POST   | `/notes/{title}` | Update a note        |
| DELETE | `/notes/{title}` | Delete a note        |

###  Tools

* FastAPI
* File System
* `os` module
* Git branches for development

---

##  Task 5: Simple Contact API (Path & Query Parameters)

###  Goal

Develop a contact management system using FastAPI.

###  Features

* Contact model: `name`, `phone`, `email`
* Store contacts in a Python dictionary
* Use query and path parameters
* Graceful handling of invalid input

###  Endpoints

| Method | Endpoint               | Description                       |
| ------ | ---------------------- | --------------------------------- |
| POST   | `/contacts/`           | Add a new contact                 |
| GET    | `/contacts/?name=John` | Get contact by name (query param) |
| PUT    | `/contacts/{name}`     | Update contact by name            |
| DELETE | `/contacts/{name}`     | Delete contact by name            |

###  Tools

* FastAPI
* In-memory dictionary
* Path & query parameters

---

##  Setup Instructions

1. **Clone the Repository**

```bash
git clone https://github.com/gracequaye1/KodeCampTask4_FastAPI.git
cd KodeCampTask4_FastAPI
```

2. **Create a Virtual Environment**

```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

3. **Install Dependencies**

```bash
pip install -r requirements.txt
```

4. **Run the FastAPI App**

```bash
uvicorn main:app --reload
```

---

##  Version Control Practice

Each task is tracked using descriptive Git commit messages. Feature development for Task 4 was done using branches to simulate real-world development workflow.

---

## Contributions

If you'd like to contribute or suggest changes, feel free to fork and raise a pull request. All contributions are welcome!

---

