total = 0

while True:
    expense = float(input("Enter expense amount: "))
    total += expense

    choice = input("Add another expense? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\nTotal Spent =", total)