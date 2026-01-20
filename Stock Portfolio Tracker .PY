import csv
import os
from datetime import datetime

# Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180.25,  # Apple
    "TSLA": 250.75,   # Tesla
    "MSFT": 335.50,   # Microsoft
    "GOOGL": 145.80,  # Alphabet
    "AMZN": 175.90,   # Amazon
    "NVDA": 950.00,   # NVIDIA
    "META": 485.25,   # Meta
    "BRK-B": 410.30,  # Berkshire Hathaway
    "JPM": 198.45,    # JPMorgan Chase
    "JNJ": 151.20     # Johnson & Johnson
}

def display_welcome():
    """Display welcome message and available stocks"""
    print("=" * 50)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 50)
    print("\nAvailable stocks and their current prices:")
    print("-" * 30)
    
    # Display stocks in a formatted way
    for i, (stock, price) in enumerate(STOCK_PRICES.items(), 1):
        print(f"{i:2}. {stock:6} : ${price:.2f}")
    print()

def get_user_portfolio():
    """Get stock names and quantities from user"""
    portfolio = {}
    
    print("Enter your stock holdings (type 'done' when finished):")
    print("-" * 40)
    
    while True:
        # Get stock symbol
        stock_symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()
        
        if stock_symbol == 'DONE':
            break
        
        # Check if stock exists in our dictionary
        if stock_symbol not in STOCK_PRICES:
            print(f"Error: '{stock_symbol}' not found in available stocks.")
            print("Please choose from:", ", ".join(STOCK_PRICES.keys()))
            continue
        
        # Get quantity
        while True:
            try:
                quantity = float(input(f"Enter quantity of {stock_symbol}: "))
                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        
        # Add to portfolio
        if stock_symbol in portfolio:
            portfolio[stock_symbol] += quantity
        else:
            portfolio[stock_symbol] = quantity
        
        print(f"Added {quantity} shares of {stock_symbol} to portfolio.")
    
    return portfolio

def calculate_portfolio_value(portfolio):
    """Calculate total investment value"""
    total_value = 0
    stock_details = []
    
    print("\n" + "=" * 60)
    print("PORTFOLIO SUMMARY")
    print("=" * 60)
    print(f"{'Stock':10} {'Quantity':12} {'Price':10} {'Value':12}")
    print("-" * 60)
    
    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * quantity
        total_value += value
        stock_details.append({
            'stock': stock,
            'quantity': quantity,
            'price': price,
            'value': value
        })
        
        # Display each stock's details
        print(f"{stock:10} {quantity:12.2f} ${price:9.2f} ${value:11.2f}")
    
    print("-" * 60)
    print(f"{'TOTAL VALUE':22} ${total_value:11.2f}")
    print("=" * 60)
    
    return total_value, stock_details

def save_to_file(total_value, stock_details, portfolio):
    """Save portfolio to a file (txt and csv)"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save to text file
    txt_filename = f"portfolio_summary_{timestamp}.txt"
    with open(txt_filename, 'w') as f:
        f.write("=" * 50 + "\n")
        f.write("          STOCK PORTFOLIO SUMMARY\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"{'Stock':10} {'Quantity':12} {'Price':10} {'Value':12}\n")
        f.write("-" * 50 + "\n")
        
        for details in stock_details:
            f.write(f"{details['stock']:10} {details['quantity']:12.2f} ${details['price']:9.2f} ${details['value']:11.2f}\n")
        
        f.write("-" * 50 + "\n")
        f.write(f"{'TOTAL VALUE':22} ${total_value:11.2f}\n")
        f.write("=" * 50 + "\n")
    
    # Save to CSV file
    csv_filename = f"portfolio_details_{timestamp}.csv"
    with open(csv_filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Stock', 'Quantity', 'Price', 'Value'])
        
        for details in stock_details:
            writer.writerow([details['stock'], details['quantity'], details['price'], details['value']])
        
        writer.writerow([])
        writer.writerow(['TOTAL VALUE', '', '', total_value])
        writer.writerow(['Generated on', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
    
    print(f"\nPortfolio summary saved to '{txt_filename}'")
    print(f"Portfolio details saved to '{csv_filename}'")

def display_menu():
    """Display main menu options"""
    print("\n" + "=" * 50)
    print("MAIN MENU")
    print("=" * 50)
    print("1. View available stocks and prices")
    print("2. Enter/Update portfolio holdings")
    print("3. Calculate portfolio value")
    print("4. Save portfolio to file")
    print("5. Exit")
    print("-" * 50)

def main():
    """Main program function"""
    portfolio = {}
    total_value = 0
    stock_details = []
    
    print("Welcome to the Stock Portfolio Tracker!")
    
    while True:
        display_menu()
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            display_welcome()
        
        elif choice == '2':
            portfolio = get_user_portfolio()
            if portfolio:
                print(f"\nPortfolio updated. You have {len(portfolio)} stock(s) in your portfolio.")
        
        elif choice == '3':
            if not portfolio:
                print("\nYour portfolio is empty. Please add stocks first (Option 2).")
            else:
                total_value, stock_details = calculate_portfolio_value(portfolio)
        
        elif choice == '4':
            if not portfolio:
                print("\nYour portfolio is empty. Please add stocks first (Option 2).")
            elif total_value == 0:
                print("\nPlease calculate portfolio value first (Option 3).")
            else:
                save_to_file(total_value, stock_details, portfolio)
        
        elif choice == '5':
            print("\nThank you for using the Stock Portfolio Tracker!")
            print("Goodbye!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()  