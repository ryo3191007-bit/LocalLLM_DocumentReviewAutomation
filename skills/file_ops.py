from pathlib import Path

BASE = Path("/workspace")


def create_file(path, content):
    full = BASE / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content)
    return f"file created: {path}"


def read_file(path):
    full = BASE / path
    if not full.exists():
        return "file not found"
    return full.read_text()


def update_file(path, content):
    full = BASE / path
    if not full.exists():
        return "file not found"
    full.write_text(content)
    return f"file updated: {path}"


def delete_file(path):
    full = BASE / path
    if not full.exists():
        return "file not found"
    full.unlink()
    return f"file deleted: {path}"


def list_files(path=""):
    full = BASE / path
    if not full.exists():
        return []
    return [str(p.relative_to(BASE)) for p in full.rglob("*") if p.is_file()]