from expense_cli import create_expense, add_expense, get_total


def test_create_expense():
    result = create_expense("Tea", 2.50, "Food")
    assert result["title"] == "Tea"
    assert result["amount"] == 2.50
    assert result["category"] == "Food"


def test_get_total():
    expenses = []
    add_expense(expenses, "Coffee", 4.50, "Drink")
    add_expense(expenses, "Dosa", 3.50, "Food")
    assert get_total(expenses) == 8.0
