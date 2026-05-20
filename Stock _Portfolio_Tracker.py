# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}

total_value = 0

print("Welcome to Stock Portfolio Tracker")
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Number of stocks user wants to add
n = int(input("\nHow many different stocks do you own? "))

for i in range(n):
    stock_name = input("Enter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not found. Skipping...")

# Calculate total investment
print("\nYour Portfolio:")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_value += investment

    print(f"{stock} -> {quantity} shares -> ${investment}")

print("\nTotal Investment Value: $", total_value)

#Save to a text file
with open("Portfolio_Report.txt", "a") as file:
    file.write("Stock Portfolio Report\n")
    file.write("----------------------\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${investment}\n")

    file.write(f"\nTotal Investment Value = ${total_value}")

print("Portfolio report saved to portfolio_report.txt")
