# CodeAlpha_Stock_Portfolio_Tracker

A beginner-friendly Python project for the CodeAlpha Python Programming Internship. This tool calculates a user's total stock portfolio value using a hardcoded price dictionary, interactive console input, and optional file saving (TXT/CSV).

## Features

- Hardcoded stock prices stored in a dictionary
- Interactive prompts for stock symbols and quantities
- Validates symbols against the dictionary (AAPL, TSLA, GOOG, AMZN, MSFT)
- Shows per-stock subtotal and total portfolio value
- Optionally saves the summary as `.txt`, `.csv`, or both into `output/`
- Clean formatting using f-strings and structured functions

## Project Structure

```
CodeAlpha_Stock_Portfolio_Tracker/
├── stock_tracker.py
├── README.md
├── output/
│   ├── portfolio_summary.txt
│   └── portfolio_summary.csv
└── sample_output.txt
```

## Setup and Run

Requirements: Python 3.8+

```bash
cd CodeAlpha_Stock_Portfolio_Tracker
python stock_tracker.py
```

Follow the on-screen prompts to enter your stocks and quantities. At the end, choose whether to save the results as `.txt`, `.csv`, both, or not at all.

## Example Interaction

```
Welcome to CodeAlpha Stock Portfolio Tracker!

How many stocks do you own? 3

Enter stock symbol #1 (e.g., AAPL): AAPL
Enter quantity: 5

Enter stock symbol #2 (e.g., AAPL): TSLA
Enter quantity: 2

Enter stock symbol #3 (e.g., AAPL): GOOG
Enter quantity: 4

-------------------------------------------------
Investment Summary:
AAPL → 5 × $180 = $900
TSLA → 2 × $250 = $500
GOOG → 4 × $140 = $560
-------------------------------------------------
Total Portfolio Value = $1960

Would you like to save the summary?
1) .txt  2) .csv  3) both  4) don't save
Choose an option (1-4): 1

Summary saved to 'output/portfolio_summary.txt'
```

See `sample_output.txt` for another example.

## Notes

- If you enter an unknown symbol, you will be prompted to try again with a valid one.
- The prices are intentionally hardcoded to practice dictionaries.


