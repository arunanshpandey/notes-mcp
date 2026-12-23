import pytest
import importlib

main = importlib.import_module("notes_mcp.main")


@pytest.fixture(autouse=True)
def setup_notes(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "FILE", tmp_path / "notes.json")


def test_create_note():
    result = main.create_note("Python", "Learn MCP")
    assert "created successfully" in result


def test_read_note():
    main.create_note("Python", "Learn MCP")
    assert main.read_note("Python") == "Learn MCP"


def test_list_notes():
    main.create_note("Python", "Learn MCP")
    assert main.list_notes() == ["Python"]


def test_search_notes():
    main.create_note("Python", "Learn MCP")
    assert main.search_notes("MCP") == ["Python"]


def test_update_note():
    main.create_note("Python", "Learn MCP")
    main.update_note("Python", "MCP completed")
    assert main.read_note("Python") == "MCP completed"


def test_delete_note():
    main.create_note("Python", "Learn MCP")
    main.delete_note("Python")
    assert main.list_notes() == []


def test_duplicate_note():
    main.create_note("Python", "Learn MCP")
    result = main.create_note("Python", "New content")
    assert result == "Error: Note already exists."


def test_missing_note():
    assert main.read_note("Unknown") == "Error: Note not found."


def test_empty_title():
    assert main.create_note("", "Content") == "Error: Title cannot be empty."


def test_delete_missing_note():
    assert main.delete_note("Unknown") == "Error: Note not found."


def test_corrupted_json():
    main.FILE.write_text("Invalid JSON")

    with pytest.raises(ValueError, match="Notes file is corrupted"):
        main.load_notes()


def test_invalid_format():
    main.FILE.write_text('["Python", "MCP"]')

    with pytest.raises(ValueError, match="Invalid notes format"):
        main.load_notes()


def test_invalid_content():
    main.FILE.write_text('{"Python": 123}')

    with pytest.raises(ValueError, match="Invalid note content"):
        main.load_notes()


def test_read_failure(monkeypatch):
    def fail(*args, **kwargs):
        raise PermissionError("Access denied")

    monkeypatch.setattr(main, "open", fail, raising=False)

    with pytest.raises(RuntimeError, match="Unable to read notes file"):
        main.load_notes()


def test_write_failure(monkeypatch):
    def fail(*args, **kwargs):
        raise PermissionError("Access denied")

    monkeypatch.setattr(main, "open", fail, raising=False)

    with pytest.raises(RuntimeError, match="Unable to save notes"):
        main.save_notes({})
