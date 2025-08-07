from typing import List
import json


def extract_books_from_text(text: str) -> List[dict]:
    """
    Extract book info from text. Each non-empty line is considered a book.
    If the line contains ' - ', treat as 'Title - Author'.
    """
    books = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if ' - ' in line:
            title, author = line.split(' - ', 1)
            books.append({'title': title.strip(), 'author': author.strip()})
        else:
            books.append({'title': line})
    return books

async def add_books_with_agent(agent, books: List[dict]) -> List[dict]:
    results = []
    for book in books:
        if 'author' in book:
            prompt = f"Add a new book titled '{book['title']}' by '{book['author']}'"
        else:
            prompt = f"Add a new book titled '{book['title']}'"
        add_result = await agent.run(prompt)
        try:
            add_parsed = json.loads(add_result)
            if 'result' in add_parsed:
                results.append(add_parsed['result'])
            else:
                results.append({**book, "result": add_parsed})
        except Exception:
            results.append({**book, "result": add_result})
    return results

