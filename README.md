
# Notes Manager MCP Server

A Python-based Model Context Protocol (MCP) server that allows
AI assistants such as Claude to create, manage and search notes.

## Features

- Create, read, update and delete notes
- List all saved notes
- Case-insensitive keyword search
- Persistent JSON storage
- Input validation and error handling
- 15 automated tests

## Technologies Used

- Python
- MCP SDK 2.x
- uv
- pytest
- JSON
- Claude Desktop

## Installation

Install project dependencies:

    uv sync

## Running the Server

Start the MCP Inspector:

    uv run mcp dev src/notes_mcp/main.py

Alternatively, run the server directly:

    uv run python -m notes_mcp.main

## Available Tools

| Tool | Description |
|---|---|
| create_note | Create a new note |
| read_note | Retrieve an existing note |
| list_notes | List all note titles |
| search_notes | Search by title or content |
| update_note | Modify an existing note |
| delete_note | Delete an existing note |

## Claude Desktop Integration

Add the server to claude_desktop_config.json using
the absolute paths to uv and the project directory.

Restart Claude Desktop after saving the configuration.

## Testing

Run the automated test suite:

    uv run pytest -v

The test suite covers all six tools, input validation,
corrupted JSON, invalid data formats and file access errors.

## Security

- Private notes are excluded from Git.
- Environment files are excluded from Git.
- Tests use isolated temporary files.
- Corrupted JSON is not silently overwritten.

## Future Improvements

- Atomic file writes
- Concurrent access protection
- Note categories
- Creation and modification timestamps

## Author

Arunansh Pandey
