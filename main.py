"""Command-line menu for the names list. Run with: python main.py"""

from list_manager import names as ops
from list_manager.storage import load_names, save_names

MENU = """
===== Names List Manager =====
 1. Show all names
 2. Add a name
 3. Remove a name
 4. Remove by position
 5. Search for a name
 6. Count all names
 7. Count a specific name
 8. Find a name's position
 9. Sort A-Z
10. Reverse the list
 0. Save and exit
"""


def show(names):
    if not names:
        print("The list is empty.")
        return
    for position, name in enumerate(names, start=1):
        print(f"{position}. {name}")


def ask_position():
    raw = input("Enter the position: ").strip()
    if not raw.isdigit():
        raise ops.ListError("Please enter a whole number.")
    return int(raw)


def handle(choice, names):
    """Run one menu option. Returns False when the user chooses to exit."""
    if choice == "1":
        show(names)
    elif choice == "2":
        print(f"Added '{ops.add_name(names, input('Enter a new name: '))}'.")
    elif choice == "3":
        print(f"Removed '{ops.remove_name(names, input('Name to remove: '))}'.")
    elif choice == "4":
        show(names)
        print(f"Removed '{ops.remove_at(names, ask_position())}'.")
    elif choice == "5":
        found = ops.contains(names, input("Name to search: "))
        print("Found in the list." if found else "Not in the list.")
    elif choice == "6":
        print(f"There are {len(names)} names.")
    elif choice == "7":
        print(f"Appears {ops.count(names, input('Name to count: '))} time(s).")
    elif choice == "8":
        print(f"Position: {ops.position_of(names, input('Name to find: '))}")
    elif choice == "9":
        ops.sort_names(names)
        show(names)
    elif choice == "10":
        ops.reverse_names(names)
        show(names)
    elif choice == "0":
        return False
    else:
        print("Unknown option, please choose from the menu.")
    return True


def main():
    try:
        names = load_names()
    except ValueError as error:
        print(f"Could not load saved names: {error}")
        return

    running = True
    while running:
        print(MENU)
        try:
            running = handle(input("Choose an option: ").strip(), names)
        except ops.ListError as error:
            print(f"Error: {error}")
        except (KeyboardInterrupt, EOFError):
            print()
            running = False

    save_names(names)
    print(f"Saved {len(names)} names. Goodbye!")


if __name__ == "__main__":
    main()
