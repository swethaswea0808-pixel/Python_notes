import json
from datetime import date
from pathlib import Path

DATA = Path(__file__).with_name("expenses.json")

def load():
    if not DATA.exists():
        return []
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("Could not read expenses file.")
        return []

def save(items):
    DATA.write_text(json.dumps(items, indent=4), encoding="utf-8")

def main():
    expenses = load()
    while True:
        print("\\n1 Add expense  2 List expenses  3 Total  4 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            category = input("Category: ").strip() or "Other"
            description = input("Description: ").strip()
            try:
                amount = float(input("Amount (Rs.): "))
                if amount <= 0:
                    raise ValueError
            except ValueError:
                print("Enter an amount greater than zero.")
                continue
            expenses.append({
                "date": date.today().isoformat(),
                "category": category,
                "description": description,
                "amount": round(amount, 2)
            })
            save(expenses)
            print("Expense saved.")
        elif choice == "2":
            for item in expenses:
                print(item)
            if not expenses:
                print("No expenses.")
        elif choice == "3":
            print(f"Total: Rs. {sum(x['amount'] for x in expenses):.2f}")
        elif choice == "4":
            break
        else:
            print("Choose 1 to 4.")

if __name__ == "__main__":
    main()
