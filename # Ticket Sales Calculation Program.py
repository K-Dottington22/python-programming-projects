# Ticket Sales Calculation Program

def calculate_total_income(a_tickets, b_tickets, c_tickets):
    """Calculates the total income from ticket sales."""
    class_a_price = 30
    class_b_price = 25
    class_c_price = 20
    total_income = (a_tickets * class_a_price) + (b_tickets * class_b_price) + (c_tickets * class_c_price)
    return total_income

def main():
    """Main function to take input and calculate total income."""
    a_tickets = int(input("Enter number of Class A tickets sold: "))
    b_tickets = int(input("Enter number of Class B tickets sold: "))
    c_tickets = int(input("Enter number of Class C tickets sold: "))

    total_income = calculate_total_income(a_tickets, b_tickets, c_tickets)
    print(f"Total ticket sales income: ${total_income:.2f}")

if __name__ == "__main__":
    main()
