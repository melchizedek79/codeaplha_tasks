import csv

# Manually defined stock prices (you can edit these anytime)
stock_prices = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "GOOGL": 135.20,
    "AMZN": 145.90,
    "MSFT": 320.10
}

portfolio = []
total_investment = 0

print("📈 Simple Stock Market Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))
print()

# Taking user input
for stock, price in stock_prices.items():
    shares = int(input(f"Enter number of shares you own for {stock} (Price: ${price}): "))
    investment = shares * price
    total_investment += investment

    portfolio.append([stock, price, shares, investment])

print("\n✅ Portfolio Summary:")
for item in portfolio:
    print(f"{item[0]} -> Shares: {item[2]}, Price: ${item[1]}, Investment: ${item[3]:.2f}")

print(f"\n💰 Total Investment Value: ${total_investment:.2f}")

# Saving to CSV file
filename = "stock_portfolio.csv"

with open(filename, mode="w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["Stock", "Price", "Shares", "Investment Value"])

    # Stock Data
    writer.writerows(portfolio)

    # Total Row
    writer.writerow([])
    writer.writerow(["TOTAL", "", "", total_investment])

print(f"\n📁 Data saved successfully in '{filename}'")