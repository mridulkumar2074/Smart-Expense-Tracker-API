# Smart Expense Tracker API

A simple REST API for managing personal expenses with FastAPI.

## Features
- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses overall and by category
- Delete an expense

## Installation
Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the server
Start the API locally:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Run tests
Run the test suite:

```bash
pytest -q
```

## API Endpoints
- POST /expenses
- GET /expenses
- GET /expenses/category/{category}
- GET /expenses/total
- GET /expenses/total/{category}
- DELETE /expenses/{expense_id}
