# Python List Manager

A command-line app to manage a list of names, built while learning Python and Git.
Names are saved to a JSON file, so they are still there the next time you run it.

## Features

| Option | Action |
|---|---|
| 1 | Show all names (numbered) |
| 2 | Add a name |
| 3 | Remove a name |
| 4 | Remove by position |
| 5 | Search for a name |
| 6 | Count all names |
| 7 | Count how many times a name appears |
| 8 | Find a name's position |
| 9 | Sort A–Z |
| 10 | Reverse the list |
| 0 | Save and exit |

- Invalid input (empty names, letters instead of numbers, missing names) shows an error instead of crashing.
- Searching is case-insensitive: `jaber` finds `Jaber`.
- Supports Arabic names.

## Project structure

```
python-list-manager/
├── main.py                  # Command-line menu (input/output only)
├── list_manager/
│   ├── names.py             # List operations (pure logic, no printing)
│   └── storage.py           # Save/load names as JSON
└── tests/
    └── test_list_manager.py # Unit tests
```

The logic is kept separate from the menu so it can be tested, and reused later (for example in a web app).

## How to run
Requires Python 3.9+. No external packages.

```bash
python main.py
```

Run the tests:

```bash
python -m unittest discover -s tests -t .
```

## What I learned
- Python lists, loops and conditions
- Splitting code into functions and modules
- Handling errors with custom exceptions
- Saving data with JSON safely (write to a temp file, then replace)
- Writing unit tests with `unittest`
- Git basics: commit, diff, fetch, pull
