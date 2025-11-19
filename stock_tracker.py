"""
Project: CodeAlpha Stock Portfolio Tracker
Author: Lalit Mahale
Internship: CodeAlpha Python Programming
Description: A simple portfolio tracker that calculates total stock investment using
             dictionaries, user input, and file handling.
"""

from __future__ import annotations

import csv
import os
from typing import Dict, List, Tuple


# Hardcoded dictionary of stock prices (USD)
STOCK_PRICES: Dict[str, int] = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 310,
}


def get_positive_int(prompt: str) -> int:
    """Prompt the user for a positive integer and keep asking until valid."""
    while True:
        raw_value = input(prompt).strip()
        if not raw_value:
            print("Please enter a value.")
            continue
        try:
            value = int(raw_value)
            if value <= 0:
                print("Please enter a positive integer greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please enter a whole number (e.g., 3).")


def get_user_input(prices: Dict[str, int]) -> Dict[str, int]:
    """
    Ask the user how many different stocks they own, then collect symbol and
    quantity for each. Symbols are validated against the provided price dict.

    Returns a mapping of symbol -> quantity.
    """
    print("\nHow many stocks do you own?", end=" ")
    num_stocks = get_positive_int("")

    holdings: Dict[str, int] = {}
    for i in range(1, num_stocks + 1):
        while True:
            symbol = input(f"\nEnter stock symbol #{i} (e.g., AAPL): ").strip().upper()
            if not symbol:
                print("Symbol cannot be empty. Try again.")
                continue
            if symbol not in prices:
                print(
                    f"Unknown symbol '{symbol}'. Please enter one of: "
                    + ", ".join(sorted(prices.keys()))
                )
                continue
            break

        quantity = get_positive_int("Enter quantity: ")

        # Aggregate if the user enters the same symbol multiple times
        holdings[symbol] = holdings.get(symbol, 0) + quantity

    return holdings


def calculate_portfolio(
    holdings: Dict[str, int], prices: Dict[str, int]
) -> Tuple[List[Tuple[str, int, int, int]], int]:
    """
    Calculate per-stock and total investments.

    Returns a tuple: (details, total_value)
    - details: list of tuples (symbol, quantity, unit_price, subtotal)
    - total_value: aggregate of all subtotals
    """
    details: List[Tuple[str, int, int, int]] = []
    total_value = 0
    for symbol, quantity in holdings.items():
        unit_price = prices[symbol]
        subtotal = unit_price * quantity
        details.append((symbol, quantity, unit_price, subtotal))
        total_value += subtotal
    # Sort details alphabetically by symbol for stable output
    details.sort(key=lambda row: row[0])
    return details, total_value


def render_summary_text(details: List[Tuple[str, int, int, int]], total_value: int) -> str:
    """Return a formatted multi-line text summary for console and .txt file."""
    lines: List[str] = []
    lines.append("-" * 49)
    lines.append("Investment Summary:")
    for symbol, qty, price, subtotal in details:
        lines.append(f"{symbol} -> {qty} x ${price} = ${subtotal}")
    lines.append("-" * 49)
    lines.append(f"Total Portfolio Value = ${total_value}")
    return "\n".join(lines)


def save_to_files(
    details: List[Tuple[str, int, int, int]],
    total_value: int,
    output_dir: str,
    fmt: str,
) -> Tuple[str, str]:
    """
    Save the portfolio summary in the requested format(s).

    fmt can be 'txt', 'csv', or 'both'. Returns a tuple of paths
    (txt_path or '', csv_path or '').
    """
    os.makedirs(output_dir, exist_ok=True)

    txt_path = os.path.join(output_dir, "portfolio_summary.txt") if fmt in ("txt", "both") else ""
    csv_path = os.path.join(output_dir, "portfolio_summary.csv") if fmt in ("csv", "both") else ""

    if txt_path:
        content = render_summary_text(details, total_value)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(content + "\n")

    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Subtotal"]) 
            for symbol, qty, price, subtotal in details:
                writer.writerow([symbol, qty, price, subtotal])
            writer.writerow([])
            writer.writerow(["Total", "", "", total_value])

    return txt_path, csv_path


def prompt_save_format() -> str:
    """
    Ask the user which format to save: txt, csv, both, or none.
    Returns one of: 'txt', 'csv', 'both', 'none'.
    """
    print("\nWould you like to save the summary?")
    print("1) .txt  2) .csv  3) both  4) don't save")
    while True:
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            return "txt"
        if choice == "2":
            return "csv"
        if choice == "3":
            return "both"
        if choice == "4":
            return "none"
        print("Invalid choice. Please enter 1, 2, 3, or 4.")


def main() -> None:
    print("Welcome to CodeAlpha Stock Portfolio Tracker!\n")

    holdings = get_user_input(STOCK_PRICES)
    details, total_value = calculate_portfolio(holdings, STOCK_PRICES)

    summary_text = render_summary_text(details, total_value)
    print(summary_text)

    fmt = prompt_save_format()
    if fmt != "none":
        txt_path, csv_path = save_to_files(
            details,
            total_value,
            output_dir=os.path.join(os.path.dirname(__file__), "output"),
            fmt=fmt,
        )
        saved_msgs: List[str] = []
        if txt_path:
            saved_msgs.append(f"'{os.path.relpath(txt_path, os.path.dirname(__file__))}'")
        if csv_path:
            saved_msgs.append(f"'{os.path.relpath(csv_path, os.path.dirname(__file__))}'")
        if saved_msgs:
            print("\nSummary saved to " + " and ".join(saved_msgs))
    else:
        print("\nSummary not saved.")


if __name__ == "__main__":
    main()


