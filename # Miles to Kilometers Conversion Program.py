# Miles to Kilometers Conversion Program

def miles_to_kilometers(miles):
    """Converts miles to kilometers."""
    return miles * 1.60934

def main():
    """Main function to take input and convert miles to kilometers."""
    miles = float(input("Enter miles driven: "))
    kilometers = miles_to_kilometers(miles)
    print(f"You have driven {kilometers:.2f} kilometers.")

if __name__ == "__main__":
    main()
