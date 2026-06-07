# Stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250
}

# Input from user
name = input("Enter stock name: ").upper()
qty = int(input("Enter quantity: "))

# Calculate investment
if name in stocks:
    total = stocks[name] * qty
    print("Total Investment Value =", total)
else:
    print("Stock not available")
