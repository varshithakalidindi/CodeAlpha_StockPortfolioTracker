print("Welcome to Stock Portfolio Tracker!")

stock_details = []

total_stocks = int(input("How many stocks do you have in your portfolio? "))

for stock_number in range(total_stocks):

    print(f"\nEnter details for Stock {stock_number + 1}")

    company_name = input("Enter Stock Name: ")

    while True:
        quantity = int(input("Enter Number of Shares: "))

        if quantity > 0:
            break

        print("Quantity must be greater than 0. Please try again.")

    while True:
        buying_price = float(input("Enter Buying Price per Share (₹): "))

        if buying_price > 0:
            break

        print("Buying Price must be greater than 0. Please try again.")

    while True:
        current_price = float(input("Enter Current Price per Share (₹): "))

        if current_price > 0:
            break

        print("Current Price must be greater than 0. Please try again.")

    stock_info = {
        "Stock Name": company_name,
        "Quantity": quantity,
        "Buying Price": buying_price,
        "Current Price": current_price
    }

    stock_details.append(stock_info)

print("\n========== PORTFOLIO SUMMARY ==========")

total_investment = 0
total_current_value = 0

for stock in stock_details:

    investment_value = stock["Quantity"] * stock["Buying Price"]

    current_value = stock["Quantity"] * stock["Current Price"]

    profit_loss = current_value - investment_value

    total_investment += investment_value

    total_current_value += current_value

    print(f"\nStock: {stock['Stock Name']}")

    print(f"Investment Value: ₹{investment_value:.2f}")

    print(f"Current Value: ₹{current_value:.2f}")

    if profit_loss > 0:
        print(f"Profit: +₹{profit_loss:.2f}")

    elif profit_loss < 0:
        print(f"Loss: ₹{profit_loss:.2f}")

    else:
        print("No Profit No Loss")

overall_profit_loss = total_current_value - total_investment

print("\n========== OVERALL PORTFOLIO SUMMARY ==========")

print(f"Total Investment: ₹{total_investment:.2f}")

print(f"Current Portfolio Value: ₹{total_current_value:.2f}")

if overall_profit_loss > 0:
    print(f"Overall Profit: +₹{overall_profit_loss:.2f}")
    print("Great! Your portfolio is performing well.")

elif overall_profit_loss < 0:
    print(f"Overall Loss: ₹{overall_profit_loss:.2f}")
    print("Your portfolio is currently at a loss. Monitor your investments carefully.")

else:
    print("Overall Status: No Profit No Loss")
    print("Your portfolio is stable.")