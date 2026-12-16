"""Save and load the names list as JSON so it survives between runs."""

import json
from pathlib import Path

DEFAULT_FILE = Path("names.json")


def load_names(path=DEFAULT_FILE):
    """Return the saved names, or an empty list if there is no file yet.

    A corrupted file raises ValueError instead of being silently replaced,
    so the user's data is never overwritten by accident.
    """
    path = Path(path)
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path} is not valid JSON: {error}") from error
    if not isinstance(data, list) or not all(isinstance(n, str) for n in data):
        raise ValueError(f"{path} must contain a JSON list of names.")
    return data


def save_names(names, path=DEFAULT_FILE):
    """Write the names to disk.

    Writes to a temporary file first, then replaces the old file, so a crash
    mid-write cannot leave a half-written (corrupted) file behind.
    """
    path = Path(path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(names, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)
