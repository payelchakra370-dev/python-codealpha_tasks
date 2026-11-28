
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}


def track_portfolio():

    print("\n========== STOCK PORTFOLIO TRACKER ==========")

    print("\nAvailable Stocks and Prices:")

    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: Rs. {price}")

    portfolio = {}
    total_investment = 0

    while True:

        stock = input("\nEnter Stock Symbol: ").upper().strip()

        if stock not in STOCK_PRICES:
            print("Stock not available! Please try again.")
            continue

        try:
            quantity = int(input(f"Enter Quantity of {stock}: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid quantity.")
            continue

        # Calculate individual investment
        investment = STOCK_PRICES[stock] * quantity

        # Store stock details
        portfolio[stock] = portfolio.get(stock, 0) + quantity

        # Add investment to total
        total_investment += investment

        print("\nStock Added Successfully!")

        # Ask for another stock
        choice = input(
            "\nDo you want to add another stock? (yes/no): "
        ).lower().strip()

        if choice != "yes":
            break

    # Final Portfolio Summary
    print("\n========== FINAL PORTFOLIO SUMMARY ==========")

    if not portfolio:
        print("No stocks added.")

    else:

        for stock, quantity in portfolio.items():

            price = STOCK_PRICES[stock]
            investment = price * quantity

            print(f"\nStock Name: {stock}")
            print(f"Stock Price: Rs. {price}")
            print(f"Quantity: {quantity}")
            print(f"Investment: Rs. {investment}")

        print("\n---------------------------------------------")

        print(f"TOTAL INVESTMENT: Rs. {total_investment}")

        print("---------------------------------------------")

        # Save summary
        save = input(
            "\nDo you want to save the summary? (yes/no): "
        ).lower().strip()

        if save == "yes":

            with open("portfolio.txt", "w", encoding="utf-8") as file:

                file.write("STOCK PORTFOLIO SUMMARY\n")
                file.write("=======================\n")

                for stock, quantity in portfolio.items():

                    price = STOCK_PRICES[stock]
                    investment = price * quantity

                    file.write(f"\nStock: {stock}\n")
                    file.write(f"Price: Rs. {price}\n")
                    file.write(f"Quantity: {quantity}\n")
                    file.write(f"Investment: Rs. {investment}\n")

                file.write(
                    f"\nTOTAL INVESTMENT: Rs. {total_investment}\n"
                )

            print("\nSummary saved successfully!")
            print("File Name: portfolio.txt")

        else:
            print("\nSummary not saved.")


if __name__ == "__main__":
    track_portfolio()
