# Simple Vending Machine Program (AED)

items = {
    "A1": {"name": "Coffee", "price": 10, "stock": 5},
    "A2": {"name": "Coke", "price": 5, "stock": 5},
    "B1": {"name": "Chocolate Bar", "price": 5, "stock": 5}
}

print("Welcome to the Vending Machine")

while True:
    print("\nMenu:")
    for code in items:
        item = items[code]
        print(code, "-", item["name"], "-", item["price"], "AED | Stock:", item["stock"])

    choice = input("Enter item code (or Q to quit): ").upper()

    if choice == "Q":
        print("Thank you for using the vending machine.")
        break

    if choice not in items:
        print("Invalid selection. Please try again.")
        continue

    if items[choice]["stock"] == 0:
        print("Item out of stock.")
        continue

    price = items[choice]["price"]
    money = 0

    while money < price:
        try:
            amount = int(input("Insert money (AED): "))
            if amount <= 0:
                print("Insert a valid amount.")
            else:
                money += amount
        except:
            print("Invalid input.")

    items[choice]["stock"] -= 1
    change = money - price

    print(items[choice]["name"], "dispensed.")
    print("Change returned:", change, "AED")

    again = input("Buy another item? (Y/N): ").upper()
    if again != "Y":
        print("Goodbye!")
        break
