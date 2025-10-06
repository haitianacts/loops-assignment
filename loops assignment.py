PRICES = {
    'Taco': 2.99,
    'Burrito': 3.99,
    'Nachos': 5.00,
    'Soft Drink': 1.00
}


# --- Function to display the menu ---
def print_menu():
    print("Taco Palace Menu")
    # Menu items
    print(f"1. Taco          ${PRICES['Taco']:.2f}")
    print(f"2. Burrito       ${PRICES['Burrito']:.2f}")
    print(f"3. Nachos        ${PRICES['Nachos']:.2f}")
    print(f"4. Soft Drink    ${PRICES['Soft Drink']:.2f}")
    # Quit option
    print("5. Quit")
    print("\n")
    print(f"Enter 1-4 to order, or 5 to quit:")


# --- Function to get user input for menu selection ---
def get_item_and_price(option_number):
    items = list(PRICES.keys())
    prices = list(PRICES.values())

    # Check if the option is valid (1-4 for food/drink)
    if 1 <= option_number <= len(items):
        item = items[option_number - 1]
        price = prices[option_number - 1]
        print(f"You have selected {item}")
        return item, price
    else:
        # Invalid selection
        return None, None


# --- Main Program Logic ---
def run_ordering_system():
    # Welcome message
    print("Welcome to Taco Palace, please view the menu below and enter the number that represents your selection.")

    # Initialize variables
    total_due = 0.00
    order_list = []

    done = False

    while not done:

        # Display the menu
        print_menu()

        # Get user input and ensure it's a valid integer
        user_input_valid = False
        while not user_input_valid:
            try:
                selection = int(input("> "))
                if 1 <= selection <= 5:
                    user_input_valid = True
                else:
                    print("Please enter a number from the menu (1-5).")
            except ValueError:
                print("Invalid input. Please enter a number.")

        # Process the selection
        if selection == 5:
            done = True  # Exit the loop
        else:
            # Get the item and price for the selection
            item_name, price = get_item_and_price(selection)

            if item_name:
                # Update total and order list
                total_due += price
                order_list.append(item_name)

                # Show current total
                print(f"Current Order: {', '.join(order_list)} | Total: ${total_due:.2f}")

    # --- End of Ordering - Print Summary ---

    if not order_list:
        print("\nThank you for visiting! You did not order anything. Your total is $0.00.")
    else:
        # Print final order summary and total
        print("\n--- Order Summary ---")
        print(f"You ordered a: {', '.join(order_list)}")
        print(f"Your final total is: ${total_due:.2f}")
        print("Thank you for your order! Enjoy your Taco Palace meal.")


# Execute the main function
if __name__ == "__main__":
    run_ordering_system()