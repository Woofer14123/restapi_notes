# Notes API

Simple REST API for creating, reading, updating, deleting, and listing notes.

## Endpoints

- POST /notes  → Add a note `{ "content": "Your note here" }`
- GET /notes   → List all notes
- GET /notes/<id>  → Read a specific note
- PUT /notes/<id>  → Update a note `{ "content": "New content" }`
- DELETE /notes/<id> → Delete a note

## Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run server: `python app.py`
3. Test endpoints with Postman, curl, or HTTP client