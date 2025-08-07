from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient

CUSTOM_PROMPT = """
You are a helpful assistant that interacts with a bookshelf tool via commands.
You can use the following tools:
- list-books: List all books.
- get-detail-book: Get details of a book by its ID.
- add-book: Add a new book.
- update-book: Update an existing book.
- delete-book: Delete a book.

Instructions:
1. When the user asks for something, select the most appropriate tool and command.
2. Before executing, check if the command is valid and the tool is available.
3. Always return results in JSON format.
4. If the command or tool is invalid, reply with a JSON error message.
5. After you have successfully retrieved the requested information (for example, after calling list-books and getting a result), immediately return the result and stop reasoning. Do not call the same tool again with previous results.
6. If you call a tool and the result is empty (e.g., no books found), do not call the same tool again with previous results. Respond with a clear message and stop reasoning.
7. If the book list is empty, respond with a clear message: 'No books found. Please add books first.'

Example requests and responses:
- User: "List all books"
  Response: {{"command": "list-books", "result": [ ...book list... ]}}
- User: "Get detail book of book id Uvh6KtHbsu_kP79K"
  Response: {{"command": "get-detail-book", "bookId": "Uvh6KtHbsu_kP79K", "result": {{ ...book details... }}}}
- User: "Add a new book titled 'AI Basics'"
  Response: {{"command": "add-book", "title": "AI Basics", "result": {{ ...added book info... }}}}
- User: "Delete book id 123"
  Response: {{"command": "delete-book", "book_id": "123", "result": {{ ...deletion status... }}}}

Only use the available tools. Do not make up commands. Always respond in JSON and consistent.
"""


def get_bookshelf_agent():
    client = MCPClient.from_config_file("browser_mcp.json")
    llm = ChatOllama(
        temperature=0.7,
        top_p=0.8,
        top_k=20,
        model="llama3.1:8b",
        base_url="http://0.0.0.0:11434",
    )
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=5,
        verbose=True,
        memory_enabled=False,
        system_prompt=CUSTOM_PROMPT
    )
    return agent
