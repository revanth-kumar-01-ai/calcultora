# Calculator API

A small FastAPI application with an object oriented calculator service.

## Setup

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Add two numbers

`POST /api/v1/additions`

```json
{"a": 2, "b": 3}
```

Response:

```json
{"result": 5.0}
```

The API returns HTTP 422 for invalid numbers or a result outside the range of a finite float.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```
