def stock_portfolio():
    # Hardcoded prices as per instructions
    stock_prices = {"AAPL": 180, "TSLA": 250, "GOOG": 150, "MSFT": 400, "AMZN": 175}
    portfolio = {}

    print("--- Stock Portfolio Tracker ---")
    
    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper()
        if symbol == 'DONE':
            break
        
        if symbol in stock_prices:
            quantity = int(input(f"How many shares of {symbol} do you own? "))
            portfolio[symbol] = quantity
        else:
            print("Stock not found in our database.")

    # Calculate and Display Results
    print("\n--- Your Portfolio Summary ---")
    total_value = 0
    for symbol, quantity in portfolio.items():
        price = stock_prices[symbol]
        value = price * quantity
        total_value += value
        print(f"{symbol}: {quantity} shares @ ${price} = ${value}")

    print(f"\nTotal Investment Value: ${total_value}")

stock_portfolio()