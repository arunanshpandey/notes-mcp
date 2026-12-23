from mcp.server.mcpserver import MCPServer
import json
from pathlib import Path

mcp = MCPServer("Notes Manager")

FILE = Path(__file__).resolve().parents[2] / "notes.json"


def load_notes():
    try:
        with open(FILE, "r", encoding="utf-8") as file:
            notes = json.load(file)

            if not isinstance(notes, dict):
                raise ValueError("Invalid notes format.")

            if not all(isinstance(value, str) for value in notes.values()):
                raise ValueError("Invalid note content.")

            return notes

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        raise ValueError("Notes file is corrupted.")

    except OSError:
        raise RuntimeError("Unable to read notes file.")


def save_notes(notes):
    try:
        with open(FILE, "w", encoding="utf-8") as file:
            json.dump(notes, file, indent=4)

    except OSError:
        raise RuntimeError("Unable to save notes.")


@mcp.tool()
def create_note(title: str, content: str) -> str:
    """Create a new note."""

    notes = load_notes()

    if not title.strip():
        return "Error: Title cannot be empty."

    if title in notes:
        return "Error: Note already exists."

    notes[title] = content
    save_notes(notes)

    return f"Note '{title}' created successfully!"


@mcp.tool()
def read_note(title: str) -> str:
    """Read an existing note."""

    notes = load_notes()

    if title not in notes:
        return "Error: Note not found."

    return notes[title]


@mcp.tool()
def list_notes() -> list[str]:
    """List all saved note titles."""

    notes = load_notes()

    return list(notes.keys())


@mcp.tool()
def search_notes(keyword: str) -> list[str]:
    """Search notes by title or content."""

    notes = load_notes()
    results = []

    for title, content in notes.items():
        if keyword.lower() in title.lower() or keyword.lower() in content.lower():
            results.append(title)

    return results


@mcp.tool()
def update_note(title: str, content: str) -> str:
    """Update an existing note."""

    notes = load_notes()

    if title not in notes:
        return "Error: Note not found."

    notes[title] = content
    save_notes(notes)

    return f"Note '{title}' updated successfully!"


@mcp.tool()
def delete_note(title: str) -> str:
    """Delete an existing note."""

    notes = load_notes()

    if title not in notes:
        return "Error: Note not found."

    del notes[title]
    save_notes(notes)

    return f"Note '{title}' deleted successfully!"


if __name__ == "__main__":
    mcp.run()
