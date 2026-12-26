# Stock Portfolio Tracker

A command-line Python tool that calculates your total investment value from the stocks and quantities you enter.

Built as **Task 2** of the CodeAlpha Python Programming Internship.

## Features

- Predefined stock prices stored in a dictionary
- Accepts multiple stocks and combines repeat entries
- Validates stock symbols and quantities
- Shows a formatted summary table
- Optionally saves the report as `.csv` or `.txt`

## Requirements

Python 3.6 or later. No external libraries.

## How to Run

```bash
git clone https://github.com/<your-username>/CodeAlpha_StockPortfolioTracker.git
cd CodeAlpha_StockPortfolioTracker
python portfolio_tracker.py
```

## Available Stocks

| Symbol | Price (USD) |
|--------|-------------|
| AAPL   | 180 |
| TSLA   | 250 |
| GOOGL  | 140 |
| MSFT   | 410 |
| AMZN   | 175 |

These are fixed sample prices, not live market data.

## Sample Output

For 10 AAPL and 4 TSLA:

```text
--------------------------------------
Stock      Qty     Price         Value
--------------------------------------
AAPL        10       180         1,800
TSLA         4       250         1,000
--------------------------------------
Total Investment (USD)           2,800
--------------------------------------
```

## Concepts Used

Dictionaries, input/output, arithmetic, exception handling, file handling (`csv`)

## Author

**Your Name**, Python Programming Intern at CodeAlpha
