from fastapi import FastAPI
from router import handle_command

app = FastAPI(title="MCP Command Station")

@app.get("/")
def home():
    return {"message": "Welcome to MCP Command Station"}

@app.get("/command/{cmd}")
def execute_command(cmd: str):
    """
    Endpoint that receives a command and returns a structured MCP-style response.
    """
    response = handle_command(cmd)
    return {"MCP_Response": response}
