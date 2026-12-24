import pandas as pd
import matplotlib.pyplot as plt
import random

# ---------- STOCK MARKET APPLICATION ----------

stocks = {
    "Company_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

    "Company_Name": [
        "Reliance Industries",
        "Tata Consultancy Services",
        "Infosys",
        "HDFC Bank",
        "ICICI Bank",
        "Wipro",
        "Bharti Airtel",
        "ITC",
        "State Bank of India",
        "Tata Motors"
    ],

    "Stock_Price": [
        2500, 3500, 1500, 1600, 1000,
        450, 1200, 400, 750, 900
    ]
}

df = pd.DataFrame(stocks)

# Save original prices for comparison
df["Previous_Price"] = df["Stock_Price"].copy()
df["Price_Change"] = 0

wallet = 0
portfolio = {}


# FUNCTION 1: SHOW STOCKS

def show_stocks():
    print("\nAVAILABLE STOCKS")
    print(df.to_string(index=False))


# FUNCTION 2: ADD MONEY

def add_money(wallet):

    amount = int(input("Enter amount to add: "))

    if amount > 0:
        wallet += amount
        print(f"Wallet Balance: ₹{wallet}")
    else:
        print("Enter a valid amount")

    return wallet


# FUNCTION 3: BUY STOCKS

def buy_stocks(wallet):

    company_id = int(input("Enter Company ID: "))

    company = df[df["Company_ID"] == company_id]

    if company.empty:
        print("Company not found")
        return wallet

    company_name = company["Company_Name"].iloc[0]
    price = company["Stock_Price"].iloc[0]

    print(f"Company: {company_name}")
    print(f"Stock Price: ₹{price}")

    quantity = int(input("Enter number of shares (1-10): "))

    if not 1 <= quantity <= 10:
        print("Enter shares between 1 and 10")
        return wallet

    total_cost = price * quantity

    print(f"Total Cost: ₹{total_cost}")

    if wallet >= total_cost:

        wallet -= total_cost

        portfolio[company_name] = (
            portfolio.get(company_name, 0) + quantity
        )

        print("Shares purchased successfully")
        print(f"Remaining Wallet: ₹{wallet}")

    else:
        print("Insufficient wallet balance")

    return wallet


# FUNCTION 4: SELL STOCKS

def sell_stocks(wallet):

    company_id = int(input("Enter Company ID: "))

    company = df[df["Company_ID"] == company_id]

    if company.empty:
        print("Company not found")
        return wallet

    company_name = company["Company_Name"].iloc[0]
    price = company["Stock_Price"].iloc[0]

    quantity = int(input("Enter shares to sell (1-10): "))

    if not 1 <= quantity <= 10:
        print("Enter shares between 1 and 10")
        return wallet

    owned_shares = portfolio.get(company_name, 0)

    if owned_shares >= quantity:

        total_sell = price * quantity

        wallet += total_sell

        portfolio[company_name] -= quantity

        if portfolio[company_name] == 0:
            del portfolio[company_name]

        print("Shares sold successfully")
        print(f"Amount Received: ₹{total_sell}")
        print(f"Wallet Balance: ₹{wallet}")

    else:
        print("You do not own enough shares")

    return wallet


# FUNCTION 5: VIEW PORTFOLIO

def show_portfolio():

    if not portfolio:
        print("Your portfolio is empty")
        return

    print("\nYOUR PORTFOLIO")

    for company_name, quantity in portfolio.items():

        company = df[df["Company_Name"] == company_name]
        price = company["Stock_Price"].iloc[0]

        current_value = price * quantity

        print(
            f"{company_name} | "
            f"Shares: {quantity} | "
            f"Current Value: ₹{current_value}"
        )


# FUNCTION 6: UPDATE STOCK PRICES

def update_prices():

    df["Previous_Price"] = df["Stock_Price"].copy()

    for index, row in df.iterrows():

        old_price = row["Stock_Price"]

        change = random.randint(-100, 100)

        new_price = max(1, old_price + change)

        df.loc[index, "Stock_Price"] = new_price

    df["Price_Change"] = (
        df["Stock_Price"] - df["Previous_Price"]
    )

    print("\nStock prices updated successfully")
    print(df.to_string(index=False))


# FUNCTION 7: STOCK PRICE CHART

def stock_chart():

    plt.figure(figsize=(12, 6))

    plt.bar(
        df["Company_Name"],
        df["Stock_Price"]
    )

    plt.xlabel("Company Name")
    plt.ylabel("Stock Price (₹)")
    plt.title("Stock Market Company Prices")

    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()


# FUNCTION 8: PRICE CHANGE CHART

def price_change_chart():

    plt.figure(figsize=(12, 6))

    plt.bar(
        df["Company_Name"],
        df["Price_Change"]
    )

    plt.xlabel("Company Name")
    plt.ylabel("Price Change (₹)")
    plt.title("Stock Price Increase and Decrease")

    plt.axhline(0, color="black")
    plt.xticks(rotation=90)

    plt.tight_layout()
    plt.show()

    highest = df.loc[df["Price_Change"].idxmax()]

    if highest["Price_Change"] > 0:
        print("\nCompany with Highest Price Increase:")
        print("Company:", highest["Company_Name"])
        print("Increase: ₹", highest["Price_Change"])
    else:
        print("\nNo company experienced a price increase.")


# FUNCTION 9: FINAL SUMMARY

def final_summary(wallet):

    portfolio_value = 0

    for company_name, quantity in portfolio.items():

        company = df[df["Company_Name"] == company_name]

        price = company["Stock_Price"].iloc[0]

        portfolio_value += price * quantity

    total_value = wallet + portfolio_value

    print("\n===== FINAL SUMMARY =====")
    print(f"Wallet Balance: ₹{wallet}")
    print(f"Portfolio Value: ₹{portfolio_value}")
    print(f"Total Account Value: ₹{total_value}")


# ---------- MAIN PROGRAM ----------

while True:

    print("\n===== STOCK MARKET APPLICATION =====")

    print("1. Show Stocks")
    print("2. Add Money")
    print("3. Buy Stocks")
    print("4. Sell Stocks")
    print("5. Check Wallet")
    print("6. View Portfolio")
    print("7. Update Stock Prices")
    print("8. Stock Price Chart")
    print("9. Price Change Chart")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_stocks()

    elif choice == "2":
        wallet = add_money(wallet)

    elif choice == "3":
        wallet = buy_stocks(wallet)

    elif choice == "4":
        wallet = sell_stocks(wallet)

    elif choice == "5":
        print(f"Wallet Balance: ₹{wallet}")

    elif choice == "6":
        show_portfolio()

    elif choice == "7":
        update_prices()

    elif choice == "8":
        stock_chart()

    elif choice == "9":
        price_change_chart()

    elif choice == "10":
        final_summary(wallet)
        print("Thank you for using Stock Market Application!")
        break

    else:
        print("Invalid choice")