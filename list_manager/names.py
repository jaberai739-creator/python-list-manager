"""Operations on a list of names.

Every function returns a result instead of printing, so the logic can be
tested and reused without the command-line menu. Names are compared
case-insensitively ("Jaber" and "jaber" are the same name), because users
type them inconsistently.
"""


class ListError(ValueError):
    """A name operation could not be completed (bad input or missing name)."""


def clean_name(raw):
    """Return the name stripped of extra spaces, or raise if it is empty."""
    name = " ".join(raw.split())
    if not name:
        raise ListError("Name cannot be empty.")
    return name


def _find_index(names, name):
    """Return the index of `name` (case-insensitive), or None if absent."""
    target = name.casefold()
    for i, existing in enumerate(names):
        if existing.casefold() == target:
            return i
    return None


def add_name(names, raw):
    """Add a name and return it. Duplicates are allowed, as in a guest list."""
    name = clean_name(raw)
    names.append(name)
    return name


def remove_name(names, raw):
    """Remove the first matching name and return the removed value."""
    name = clean_name(raw)
    index = _find_index(names, name)
    if index is None:
        raise ListError(f"'{name}' is not in the list.")
    return names.pop(index)


def remove_at(names, position):
    """Remove the name at a 1-based position (as shown in the menu)."""
    if not names:
        raise ListError("The list is empty.")
    if not 1 <= position <= len(names):
        raise ListError(f"Position must be between 1 and {len(names)}.")
    return names.pop(position - 1)


def contains(names, raw):
    return _find_index(names, clean_name(raw)) is not None


def count(names, raw):
    target = clean_name(raw).casefold()
    return sum(1 for existing in names if existing.casefold() == target)


def position_of(names, raw):
    """Return the 1-based position of the first match."""
    name = clean_name(raw)
    index = _find_index(names, name)
    if index is None:
        raise ListError(f"'{name}' is not in the list.")
    return index + 1


def sort_names(names):
    names.sort(key=str.casefold)


def reverse_names(names):
    names.reverse()
