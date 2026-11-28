"""CodeAlpha Python Internship - Task 2: Stock Portfolio Tracker

- User enters stock names and quantities
- Prices come from a hardcoded dictionary
- Shows total investment value
- Optionally saves the result to a .txt or .csv file
"""

import csv

# Hardcoded stock prices (per share, in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def get_portfolio():
    """Ask the user for stock names and quantities. Returns {symbol: quantity}."""
    portfolio = {}
    print("Available stocks:", ", ".join(f"{s} (${p})" for s, p in STOCK_PRICES.items()))
    print("Type 'done' as the stock name when you are finished.\n")

    while True:
        symbol = input("Stock name: ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not available. Choose from: {', '.join(STOCK_PRICES)}")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol}: ").strip())
        except ValueError:
            print("Quantity must be a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        # If the stock was already entered, add to the existing quantity
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    return portfolio


def calculate(portfolio):
    """Return (rows, total) where rows = [(symbol, qty, price, value), ...]."""
    rows = []
    total = 0
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = qty * price
        rows.append((symbol, qty, price, value))
        total += value
    return rows, total


def display(rows, total):
    print("\n--- Portfolio Summary ---")
    print(f"{'Stock':<8}{'Qty':>6}{'Price':>10}{'Value':>12}")
    for symbol, qty, price, value in rows:
        print(f"{symbol:<8}{qty:>6}{price:>10}{value:>12}")
    print("-" * 36)
    print(f"{'Total investment:':<24}${total:>10}")


def save_txt(rows, total, filename="portfolio.txt"):
    with open(filename, "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("=======================\n")
        for symbol, qty, price, value in rows:
            f.write(f"{symbol}: {qty} shares x ${price} = ${value}\n")
        f.write(f"\nTotal investment: ${total}\n")
    print(f"Saved to {filename}")


def save_csv(rows, total, filename="portfolio.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        writer.writerows(rows)
        writer.writerow(["TOTAL", "", "", total])
    print(f"Saved to {filename}")


def main():
    print("=== Stock Portfolio Tracker ===\n")
    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks entered. Goodbye!")
        return

    rows, total = calculate(portfolio)
    display(rows, total)

    choice = input("\nSave result? (txt / csv / no): ").strip().lower()
    if choice == "txt":
        save_txt(rows, total)
    elif choice == "csv":
        save_csv(rows, total)
    else:
        print("Result not saved.")


if __name__ == "__main__":
    main()
