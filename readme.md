# MCP-Use Bookshelf API

A prototype FastAPI service for managing a bookshelf using MCP agent integration. Supports querying books and uploading PDFs to add new books, all via a simple API.

## Features
- Query your book list using natural language
- Upload a PDF to extract book data and add to your bookshelf
- All logic handled via MCP agent and tools

## Quick Start

### Requirements
- Python 3.11+
- Install dependencies:

```bash
pip install -r requirements.txt
```

### Running the API

```bash
uvicorn api:app --reload
```

## API Endpoints

### 1. Query Books
- **POST** `/ask`
- **Body:**
  ```json
  { "query": "List all books" }
  ```
- **Response:**
  ```json
  {
    "status": "success",
    "result": {
      "command": "list-books",
      "books": [ ... ]
    }
  }
  ```

### 2. Upload PDF and Query
- **POST** `/ask-with-file`
- **Body:**
  - `file`: PDF document (multipart/form-data)
  - `query`: prompt string
- **Response:**
  ```json
  {
    "status": "success",
    "result": {
      "command": "add-book",
      "books": [ ... ]
    }
  }
  ```

## Notes
- No authentication (prototype only)
- Intended for developer use and prototyping

## Project Structure
- `api.py`: FastAPI app and endpoints
- `agents/`: MCP agent logic
- `services/`: Business logic (e.g., bookshelf)
- `utils/`: Utilities (e.g., PDF extraction)

