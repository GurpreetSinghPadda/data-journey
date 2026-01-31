import csv
import os

FILENAME = "expenses.csv"

def load_expenses(filename):
    expenses = []

    # Create CSV if it doesn't exist
    if not os.path.exists(filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["category", "amount"])
            writer.writerow(["Food", 12.50])
            writer.writerow(["Transport", 8.00])
            writer.writerow(["Food", 5.75])

    # Read CSV
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "category": row["category"],
                "amount": float(row["amount"])
            })

    return expenses

def print_summary(expenses):
    totals = {}
    amounts = []

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        amounts.append(amount)
        totals[category] = totals.get(category, 0) + amount

    print("Expense Summary")
    print("----------------")
    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")

    print("----------------")
    print(f"Total spent: ${sum(amounts):.2f}")
    print(f"Average expense: ${sum(amounts)/len(amounts):.2f}")

def main():
    expenses = load_expenses(FILENAME)
    print_summary(expenses)

main()