# Corner Store Program
# Purpose: Keep track of daily sales

# Initial values
cashDrawer = 100.00  # Starting money in the drawer
taxRate = 0.075  # Sales tax rate
products = {  # A dictionary containing product details (ID, price, taxable status)
    101: {"price": 3.95, "taxable": False},
    102: {"price": 1.85, "taxable": True},
    103: {"price": 2.49, "taxable": True},
    104: {"price": 5.19, "taxable": True},
    105: {"price": 4.99, "taxable": False}
}

# Program Header
print()
print("----------[ C o r n e r S t o r e ]----------")
print()

# Loop for each sale
while True:
    subtotal = 0.0  # Reset subtotal for each new sale
    salesTax = 0.0  # Reset sales tax for each new sale
    totalSale = 0.0  # Reset total sale for each new sale

    print("\nNew Sale")
    
    # Loop for each product in the sale
    while True:
        # Enter product ID
        productID = int(input('Enter Product ID (-1 to end): '))

        if productID == -1:  # End the sale when product ID is -1
            break
        
        # Check if product ID is valid
        if productID not in products:
            print("Invalid Product ID. Please try again.")
            continue
        
        # Get the quantity for the product
        quantity = int(input('Enter Quantity: '))
        
        # Get the product's price and taxable status
        price = products[productID]["price"]
        taxable = products[productID]["taxable"]
        
        # Calculate the total cost for this item
        itemTotal = price * quantity
        subtotal += itemTotal
        
        # Calculate sales tax if the item is taxable
        if taxable:
            itemTax = itemTotal * taxRate
            salesTax += itemTax

    # Calculate total sale
    totalSale = subtotal + salesTax
    
    # Print sale details (receipt)
    print(f"\nSubtotal: ${subtotal:7.2f}")
    print(f"Sales Tax: ${salesTax:7.2f}")
    print(f"Total Sale: ${totalSale:7.2f}")

    # Add total sale to the cash drawer
    cashDrawer += totalSale

    # Ask for another sale
    anotherSale = input("Would you like another sale ('y' or 'n')? ").strip().lower()

    if anotherSale != 'y':
        break  # Exit the loop if the user doesn't want another sale

# Print final amount in the cash drawer
print(f"\nTotal in cash drawer: ${cashDrawer:7.2f}")