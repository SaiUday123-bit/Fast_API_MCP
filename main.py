from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
import uvicorn

app = FastAPI()

@app.get("/items/{item_id}", operation_id="get_item")
async def read_item(item_id: int):
    """Retrieves an item by its ID."""
    return {"item_id": item_id, "name": f"The id of Item {item_id}"}

@app.get("/users/{user_id}", operation_id="get_user")
async def read_user(user_id: int):
    """Retrieves a user by their ID."""
    return {"user_id": user_id, "name": f"The id of the User is {user_id}"}

my_api_mcp = FastApiMCP(
    app,
    name="My API MCP",
    description="MCP server for my API", 
    exclude_operations = ["get_user"]
)

my_api_mcp.mount()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
