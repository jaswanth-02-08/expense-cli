import json
def create_expense(title: str, amount: float, category: str) -> dict:
    if(amount<=0):
        raise ValueError("Amount must be greater than 0.")
    expense={
        "title": title,
        "amount": amount,
        "category": category
    }
    return expense


def add_expense(expenses: list, title: str, amount: float, category: str) -> list:
    expenses.append(create_expense(title, amount, category))
    return expenses



def get_total(expenses: list) -> float:
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total


def save_expenses(expenses: list, filename: str = "expenses.json") -> None:
    with open(filename,"w") as file:
        json.dump(expenses, file, indent=2)


def load_expense(filename: str = "expenses.json") -> list:
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def main() -> None:
    my_expense = load_expense()
    while True:
        print("\n1. Add an expense")
        print("2. Total Spent")
        print("3. Save and Quit")

        choice = int(input("Enter your Choice: "))

        match choice:
            case 1:
                title = input("Title: ")
                amount = float(input("Amount: "))
                category = input("Category: ")
                print(add_expense(my_expense, title, amount, category))
            case 2:
                print(get_total(my_expense))
            case 3:
                save_expenses(my_expense)
                print("Saved! Bye!")
                break


if __name__ == "__main__":
    main()