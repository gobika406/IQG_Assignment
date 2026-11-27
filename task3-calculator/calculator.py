def get_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a positive number.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a number.")
def get_positive_days():
    while True:
        try:
            days = int(input("Enter number of days: "))

            if days <= 0:
                print("Days must be greater than zero.")
            else:
                return days

        except ValueError:
            print("Invalid input! Enter a positive whole number.")
def get_valid_date():
    while True:
        try:
            date_input = input("Enter start date (dd/mm/yyyy): ")
            return datetime.strptime(date_input, "%d/%m/%Y")

        except ValueError:
            print("Invalid date! Please enter in dd/mm/yyyy format.")
from datetime import datetime, timedelta
name = input("Enter your name: ")
card_balance = get_positive_number("Enter card balance: ")
wallet_balance = get_positive_number("Enter wallet balance: ")
meal_cost = get_positive_number("Enter meal cost: ")
travel_cost = get_positive_number("Enter travel cost: ")
days = get_positive_days()
start = get_valid_date()
print("\nYour Details")
print("Name:", name)
print("Card Balance:", card_balance)
print("Wallet Balance:", wallet_balance)
print("Meal Cost:", meal_cost)
print("Travel Cost:", travel_cost)
print("Days:", days)
print("Start Date:", start.strftime("%d/%m/%Y"))

total_travel = travel_cost * days
total_meal = meal_cost * days
remaining_card = card_balance - total_travel
remaining_wallet = wallet_balance - total_meal

print("\n----- EXPENSE SUMMARY -----")

print("Total Travel Expense:", total_travel)
print("Total Meal Expense:", total_meal)

print("Remaining Card Balance:", remaining_card)
print("Remaining Wallet Balance:", remaining_wallet)

print("\n----- BALANCE CHECK -----")

if remaining_card < 0:
    print("Insufficient card balance.")
    print("Shortage amount:", abs(remaining_card))
else:
    print("Card balance is sufficient.")

if remaining_wallet < 0:
    print("Insufficient wallet balance.")
    print("Shortage amount:", abs(remaining_wallet))
else:
    print("Wallet balance is sufficient.")
start = get_valid_date()

end = start + timedelta(days=days - 1)

print("\n----- COMMUTE PERIOD -----")
print("Start Date:", start.strftime("%d/%m/%Y"))
print("End Date:", end.strftime("%d/%m/%Y"))