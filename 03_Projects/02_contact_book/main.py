import json
from pathlib import Path

DATA = Path(__file__).with_name("contacts.json")

def load():
    if not DATA.exists():
        return []
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("Could not read contacts file.")
        return []

def save(contacts):
    DATA.write_text(json.dumps(contacts, indent=4), encoding="utf-8")

def main():
    contacts = load()
    while True:
        print("\\n1 Add  2 List  3 Search  4 Delete  5 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if name and phone:
                contacts.append({"name": name, "phone": phone})
                save(contacts)
                print("Saved.")
            else:
                print("Name and phone are required.")
        elif choice == "2":
            for i, item in enumerate(contacts, 1):
                print(i, item["name"], item["phone"])
            if not contacts:
                print("No contacts.")
        elif choice == "3":
            term = input("Name to search: ").casefold()
            for item in contacts:
                if term in item["name"].casefold():
                    print(item)
        elif choice == "4":
            for i, item in enumerate(contacts, 1):
                print(i, item["name"])
            try:
                index = int(input("Number to delete: ")) - 1
                removed = contacts.pop(index)
                save(contacts)
                print("Deleted", removed["name"])
            except (ValueError, IndexError):
                print("Invalid contact number.")
        elif choice == "5":
            break
        else:
            print("Choose 1 to 5.")

if __name__ == "__main__":
    main()
