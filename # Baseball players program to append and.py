# Baseball players program to append and display player data

def main():
    # Open the file in append mode
    with open("players.txt", "a") as outfile:
        for i in range(3):
            print(f"Enter details for player {i+1}:")
            number = int(input("Enter player number: "))
            name = input("Enter player name: ")
            hrs = int(input("Enter home runs: "))
            outfile.write(f"{number:2d} {name} {hrs:2d}\n")

    # Reopen the file in read mode and display its contents
    print("\nUpdated Player List:")
    with open("players.txt", "r") as infile:
        for line in infile:
            print(line.strip())

# Run the program
if __name__ == "__main__":
    main()
