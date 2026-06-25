# Corner Store Program
# Purpose: Keep track of daily sales

cashDrawer = 100.00  # initial cash in the drawer
taxRate = 0.075  # sales tax rate of 7.5%

# Product data: product ID, price, quantity, and whether it's taxable
products = {
    101: {"price": 3.95, "taxable": False},
    102: {"price": 1.85, "taxable": True},
    103: {"price": 2.49, "taxable": True},
    104: {"price": 5.19, "taxable": True},
    105: {"price": 4.99, "taxable": False}
}

def process_sale():
    subtotal = 0.0
    salesTax = 0.0

    while True:
        # Get the product ID and quantity
        productID = int(input('Enter Product ID (-1 to end): '))

        if productID == -1:
            break  # End the sale when -1 is entered

        if productID not in products:
            print("Invalid Product ID. Please try again.")
            continue

        quantity = int(input('Enter Quantity: '))

        # Get product details
        price = products[productID]["price"]
        taxable = products[productID]["taxable"]

        # Calculate subtotal
        itemTotal = price * quantity
        subtotal += itemTotal

        if taxable:
            # Calculate sales tax for taxable items
            itemTax = itemTotal * taxRate
            salesTax += itemTax

    # Return the final subtotal and total tax for the sale
    totalSale = subtotal + salesTax
    return subtotal, salesTax, totalSale

# Main program loop
print("----------[ C o r n e r S t o r e ]----------")

while True:
    print("\nNew Sale")
    subtotal, salesTax, totalSale = process_sale()

    # Display sale details
    print(f"\nSubtotal: ${subtotal:7.2f}")
    print(f"Sales Tax: ${salesTax:7.2f}")
    print(f"Total Sale: ${totalSale:7.2f}")

    # Update cash drawer with the sale amount
    cashDrawer += totalSale

    # Ask if the user wants to make another sale
    anotherSale = input("Would you like another sale ('y' or 'n')? ").strip().lower()

    if anotherSale != 'y':
        break  # Exit the loop if the user doesn't want another sale

# Print final cash in drawer
print(f"\nTotal in cash drawer: ${cashDrawer:7.2f}")
