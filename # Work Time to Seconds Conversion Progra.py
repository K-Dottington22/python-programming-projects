# Work Time to Seconds Conversion Program

def work_time_to_seconds(hours, minutes):
    """Converts work time from hours and minutes to seconds."""
    return (hours * 3600) + (minutes * 60)

def main():
    """Main function to take input and convert work time to seconds."""
    hours = int(input("Enter hours worked: "))
    minutes = int(input("Enter minutes worked: "))
    total_seconds = work_time_to_seconds(hours, minutes)
    print(f"Total time worked in seconds: {total_seconds} seconds.")

if __name__ == "__main__":
    main()
