import os

NOTES_FILE = "notes.txt"

def show_notes():
    """Display all saved notes."""
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            notes = f.readlines()
            if notes:
                print("\n--- Your Notes ---")
                for i, note in enumerate(notes, 1):
                    print(f"{i}. {note.strip()}")
            else:
                print("\nNo notes found.")
    else:
        print("\nNo notes file exists yet.")

def add_note():
    """Add a new note and save it."""
    note = input("Enter your note: ")
    with open(NOTES_FILE, "a") as f:
        f.write(note + "\n")
    print("✅ Note saved!")

def search_notes():
    """Search for a keyword in notes."""
    keyword = input("Enter keyword to search: ").lower()
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            notes = f.readlines()
            matches = [note.strip() for note in notes if keyword in note.lower()]
            if matches:
                print("\n--- Search Results ---")
                for i, note in enumerate(matches, 1):
                    print(f"{i}. {note}")
            else:
                print("❌ No matching notes found.")
    else:
        print("\nNo notes file exists yet.")

def menu():
    """Main menu loop."""
    while True:
        print("\n===== Notes App =====")
        print("1. View Notes")
        print("2. Add Note")
        print("3. Search Notes")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            show_notes()
        elif choice == "2":
            add_note()
        elif choice == "3":
            search_notes()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    menu()
