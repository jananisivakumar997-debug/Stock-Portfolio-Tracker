# ============================================================
#   Stock Portfolio Tracker — CodeAlpha Task 2
#   Author  : (Your Name)
#   Purpose : Track stock investments and save results
# ============================================================

import csv
import os
from datetime import datetime

# ── Predefined stock prices (hardcoded dictionary) ──────────
STOCK_PRICES = {
    "AAPL":  182.50,   # Apple Inc.
    "TSLA":  251.00,   # Tesla Inc.
    "GOOGL": 175.30,   # Alphabet Inc.
    "MSFT":  415.20,   # Microsoft Corp.
    "AMZN":  190.80,   # Amazon.com Inc.
    "NFLX":  630.40,   # Netflix Inc.
    "META":  510.60,   # Meta Platforms Inc.
    "NVDA":  875.90,   # NVIDIA Corp.
}


def show_available_stocks():
    """Display all available stocks with their prices."""
    print("\n" + "=" * 45)
    print(f"  {'SYMBOL':<10} {'COMPANY':<22} {'PRICE (USD)':>10}")
    print("=" * 45)

    company_names = {
        "AAPL": "Apple Inc.",
        "TSLA": "Tesla Inc.",
        "GOOGL": "Alphabet Inc.",
        "MSFT": "Microsoft Corp.",
        "AMZN": "Amazon.com Inc.",
        "NFLX": "Netflix Inc.",
        "META": "Meta Platforms Inc.",
        "NVDA": "NVIDIA Corp.",
    }

    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<10} {company_names[symbol]:<22} ${price:>9.2f}")
    print("=" * 45)


def get_portfolio_from_user():
    """Prompt user to enter stock symbols and quantities."""
    portfolio = {}

    print("\n📈  Enter your stock holdings.")
    print("    Type 'done' when finished.\n")

    while True:
        symbol = input("  Stock symbol (e.g. AAPL): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"  ⚠️  '{symbol}' not found. Please choose from the list above.\n")
            continue

        try:
            qty = int(input(f"  Quantity of {symbol}: ").strip())
            if qty <= 0:
                print("  ⚠️  Quantity must be a positive number.\n")
                continue
        except ValueError:
            print("  ⚠️  Invalid quantity. Please enter a whole number.\n")
            continue

        # If stock already added, accumulate quantity
        if symbol in portfolio:
            portfolio[symbol] += qty
        else:
            portfolio[symbol] = qty

        print(f"  ✅  Added {qty} share(s) of {symbol}.\n")

    return portfolio


def calculate_portfolio(portfolio):
    """Calculate per-stock value and total investment."""
    results = []
    total = 0.0

    for symbol, qty in portfolio.items():
        price     = STOCK_PRICES[symbol]
        value     = price * qty
        total    += value
        results.append({
            "symbol":   symbol,
            "quantity": qty,
            "price":    price,
            "value":    value,
        })

    return results, total


def display_results(results, total):
    """Pretty-print the portfolio summary."""
    print("\n" + "=" * 60)
    print("               📊  PORTFOLIO SUMMARY")
    print("=" * 60)
    print(f"  {'SYMBOL':<8} {'QTY':>6}  {'PRICE (USD)':>12}  {'VALUE (USD)':>13}")
    print("-" * 60)

    for row in results:
        print(f"  {row['symbol']:<8} {row['quantity']:>6}  "
              f"${row['price']:>11.2f}  ${row['value']:>12.2f}")

    print("-" * 60)
    print(f"  {'TOTAL INVESTMENT':.<42} ${total:>12.2f}")
    print("=" * 60)


def save_to_csv(results, total, filename="portfolio_report.csv"):
    """Save portfolio results to a CSV file."""
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Generated On", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        writer.writerow([])
        writer.writerow(["Symbol", "Quantity", "Price (USD)", "Value (USD)"])

        for row in results:
            writer.writerow([row["symbol"], row["quantity"],
                             f"{row['price']:.2f}", f"{row['value']:.2f}"])

        writer.writerow([])
        writer.writerow(["", "", "Total Investment", f"{total:.2f}"])

    print(f"\n  💾  Report saved to: {filepath}")


def save_to_txt(results, total, filename="portfolio_report.txt"):
    """Save portfolio results to a plain-text file."""
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath, "w") as f:
        f.write("Stock Portfolio Report\n")
        f.write(f"Generated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 55 + "\n")
        f.write(f"{'Symbol':<8} {'Qty':>6}  {'Price':>12}  {'Value':>13}\n")
        f.write("-" * 55 + "\n")

        for row in results:
            f.write(f"{row['symbol']:<8} {row['quantity']:>6}  "
                    f"${row['price']:>11.2f}  ${row['value']:>12.2f}\n")

        f.write("-" * 55 + "\n")
        f.write(f"Total Investment : ${total:.2f}\n")

    print(f"  💾  Report saved to: {filepath}")


# ── Main Program ─────────────────────────────────────────────
def main():
    print("\n╔══════════════════════════════════════╗")
    print("║   💹  STOCK PORTFOLIO TRACKER         ║")
    print("║       CodeAlpha Internship Task 2     ║")
    print("╚══════════════════════════════════════╝")

    # Step 1 – Show available stocks
    show_available_stocks()

    # Step 2 – Collect user input
    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\n  ⚠️  No stocks entered. Exiting.\n")
        return

    # Step 3 – Calculate values
    results, total = calculate_portfolio(portfolio)

    # Step 4 – Display summary
    display_results(results, total)

    # Step 5 – Offer to save report
    print("\n  Save your portfolio report?")
    print("  [1] Save as CSV")
    print("  [2] Save as TXT")
    print("  [3] Save both")
    print("  [4] Don't save")

    choice = input("\n  Your choice (1-4): ").strip()

    if choice == "1":
        save_to_csv(results, total)
    elif choice == "2":
        save_to_txt(results, total)
    elif choice == "3":
        save_to_csv(results, total)
        save_to_txt(results, total)
    else:
        print("\n  Report not saved.")

    print("\n  Thank you for using the Portfolio Tracker! 🚀\n")


if __name__ == "__main__":
    main()
