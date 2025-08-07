# import asyncio
#
# import mcp_use
# import asyncio
# from dotenv import load_dotenv
# from langchain_ollama import ChatOllama
# from mcp_use import MCPAgent, MCPClient
# from langchain_google_genai import ChatGoogleGenerativeAI
# import json
# import re
#
#
# async def mcp():
#     # Load environment variables
#     # load_dotenv()
#
#     mcp_use.set_debug(0)
#
#     # Create MCPClient from configuration dictionary
#     client = MCPClient.from_config_file("browser_mcp.json")
#
#     # await client.create_all_sessions()
#     # session = client.get_session("bookshelf")
#     # tools = await session.list_tools()
#     # print(f"Available tools: {len(tools)}")
#
#     # Create LLM
#     llm = ChatOllama(
#         temperature=0.3,
#         top_p=0.8,
#         top_k=20,
#         model="llama3.1:8b",
#         base_url="http://0.0.0.0:11434",  # Default Ollama URL
#     )
#
#     custom_prompt = """
#     You are a helpful assistant that interacts with a bookshelf tool via commands.
#     You can use the following tools:
#     - list-books: List all books.
#     - get-detail-book: Get details of a book by its ID.
#     - add-book: Add a new book.
#     - update-book: Update an existing book.
#     - delete-book: Delete a book.
#
#     Instructions:
#     1. When the user asks for something, select the most appropriate tool and command.
#     2. Before executing, check if the command is valid and the tool is available.
#     3. Always return results in JSON format.
#     4. If the command or tool is invalid, reply with a JSON error message.
#
#     Example requests and responses:
#     - User: "List all books"
#       Response: {{"command": "list-books", "result": [ ...book list... ]}}
#     - User: "Get detail book of book id Uvh6KtHbsu_kP79K"
#       Response: {{"command": "get-detail-book", "bookId": "Uvh6KtHbsu_kP79K", "result": {{ ...book details... }}}}
#     - User: "Add a new book titled 'AI Basics'"
#       Response: {{"command": "add-book", "title": "AI Basics", "result": {{ ...added book info... }}}}
#     - User: "Delete book id 123"
#       Response: {{"command": "delete-book", "book_id": "123", "result": {{ ...deletion status... }}}}
#
#     Only use the available tools. Do not make up commands. Always respond in JSON.
#     """
#
#     # Create agent with the client
#     agent = MCPAgent(
#         llm=llm,
#         client=client,
#         max_steps=30,
#         verbose=True,
#         memory_enabled=True,
#         system_prompt=custom_prompt
#     )
#
#     # Check if the model supports tool calling
#     if hasattr(llm, 'bind_tools') or hasattr(llm, 'with_tools'):
#         print("✅ Model supports tool calling")
#     else:
#         print("❌ Model may not support tool calling")
#
#     # Run the query
#     # Stream the agent's steps
#
#     print("Agent is working...")
#     async for chunk in agent.stream_events("get book detail of CJ_8FbUeEB6uY17t"):
#         print(chunk, end="", flush=True)
#
#     print("\n🎉 Done!")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
