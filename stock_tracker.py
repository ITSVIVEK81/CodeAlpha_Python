print("=" * 50)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 50)

stocks = {
    "TCS": 3500,
    "INFY": 1500,
    "RELIANCE": 2800,
    "HDFC": 1700
}

total = 0

while True:

    stock_name = input("\nEnter stock name (or type 'done'): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:

        quantity = int(input("Enter quantity: "))

        investment = stocks[stock_name] * quantity

        total += investment

        print(f"Added {stock_name}")
        print(f"Investment = ₹{investment}")

    else:
        print("Stock not available.")

print("\n" + "=" * 50)
print("Total Investment Value = ₹", total)
print("=" * 50)