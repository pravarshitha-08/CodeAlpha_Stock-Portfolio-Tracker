"""Stock Portfolio Tracker (CodeAlpha Python Internship - Task 2)."""

import csv

# Fixed sample prices in USD (not live market data).
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 410,
    "AMZN": 175,
}


def show_prices():
    """Print the available stocks and their prices."""
    print("\nAvailable stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} ${price:,}")


def get_quantity(symbol):
    """Prompt until the user enters a positive whole number."""
    while True:
        try:
            quantity = int(input(f"Quantity of {symbol}: ").strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity > 0:
            return quantity
        print("Quantity must be greater than zero.")


def build_portfolio():
    """Collect holdings from the user as a {symbol: quantity} dictionary."""
    portfolio = {}
    while True:
        symbol = input("\nStock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            return portfolio
        if symbol not in STOCK_PRICES:
            print("Unknown symbol. Choose one from the list above.")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + get_quantity(symbol)
        print(f"Added. You now hold {portfolio[symbol]} of {symbol}.")


def summarize(portfolio):
    """Return the holding rows and the total investment value."""
    rows = [
        (symbol, quantity, STOCK_PRICES[symbol], quantity * STOCK_PRICES[symbol])
        for symbol, quantity in portfolio.items()
    ]
    total = sum(row[3] for row in rows)
    return rows, total


def format_report(rows, total):
    """Return the portfolio summary as a text table."""
    line = "-" * 38
    report = [line, f"{'Stock':<8}{'Qty':>6}{'Price':>10}{'Value':>14}", line]
    for symbol, quantity, price, value in rows:
        report.append(f"{symbol:<8}{quantity:>6}{price:>10,}{value:>14,}")
    report += [line, f"{'Total Investment (USD)':<24}{total:>14,}", line]
    return "\n".join(report)


def save_report(rows, total, file_type):
    """Save the summary as portfolio.csv or portfolio.txt."""
    filename = f"portfolio.{file_type}"
    with open(filename, "w", newline="", encoding="utf-8") as file:
        if file_type == "csv":
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            writer.writerows(rows)
            writer.writerow(["Total", "", "", total])
        else:
            file.write(format_report(rows, total) + "\n")
    return filename


def main():
    """Run the portfolio tracker."""
    print("=== Stock Portfolio Tracker ===")
    show_prices()
    try:
        portfolio = build_portfolio()
        if not portfolio:
            print("No stocks entered. Goodbye!")
            return

        rows, total = summarize(portfolio)
        print("\n" + format_report(rows, total))

        choice = input("\nSave report? (csv/txt/no): ").strip().lower()
        if choice in ("csv", "txt"):
            try:
                print(f"Saved to {save_report(rows, total, choice)}")
            except OSError as error:
                print(f"Could not save the file: {error}")
        else:
            print("Report not saved.")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")


if __name__ == "__main__":
    main()
