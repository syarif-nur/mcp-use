# api.py
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
import json
from typing import List, Optional
from agents.bookshelf_agent import get_bookshelf_agent
from services.bookshelf_service import extract_books_from_text, add_books_with_agent
from utils.pdf_utils import extract_pdf_text

app = FastAPI()
agent = get_bookshelf_agent()

@app.post("/ask")
async def ask(query: str = Form(...)):
    """
    Endpoint for query only (no file upload).
    """
    result = await agent.run(query)
    try:
        parsed = json.loads(result)
        books = parsed.get("result", [])
        if isinstance(books, list) and not books:
            books = "No books found. Please add books first."
        response = {
            "status": "success",
            "result": {
                "command": parsed.get("command"),
                "books": books
            }
        }
    except Exception:
        response = {
            "result": {
                "command": None,
                "books": result
            }
        }
    return JSONResponse(content=response)

@app.post("/ask_with_file")
async def ask_with_file(file: Optional[UploadFile] = File(None), query: str = Form(...)):
    """
    Endpoint for query and file upload (PDF).
    """
    books = []
    if file:
        pdf_bytes = await file.read()
        pdf_text = extract_pdf_text(pdf_bytes)
        titles = extract_books_from_text(pdf_text)
        books = await add_books_with_agent(agent, titles)
    result = await agent.run(query)
    try:
        parsed = json.loads(result)
        result_books = books if books else parsed.get("result", [])
        if isinstance(result_books, list) and not result_books:
            result_books = "No books found. Please add books first."
        response = {
            "status": "success",
            "result": {
                "command": parsed.get("command"),
                "books": result_books
            }
        }
    except Exception:
        response = {
            "status": "success",
            "result": {
                "command": None,
                "books": books if books else result
            }
        }
    return JSONResponse(content=response)
