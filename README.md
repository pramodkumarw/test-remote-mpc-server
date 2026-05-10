# MCP Server Sample Application

This repository includes a sample MCP server application using `fastmcp` and `mcp[cli]`.

## Files

- `main.py` - existing demo FastMCP server setup
- `mcp_server_sample.py` - sample MCP server application with example tools

## Run the sample server

1. Activate your virtual environment:

```powershell
& ".\.venv\Scripts\Activate.ps1"
```

2. Install dependencies:

```powershell
pip install -e .
```

3. Run the sample server:

```powershell
python mcp_server_sample.py
```

The server starts on `http://127.0.0.1:8000`.

## Example tools exposed by the server

- `roll_dice(n_dice: int = 1) -> list[int]`
- `add_numbers(a: float, b: float) -> float`
- `greet(name: str = "world") -> str`

## Debugging

If the server fails to start, use the MCP inspector:

```powershell
mcp inspector mcp_server_sample.py
```
