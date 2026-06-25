import random

def build_deck():
    """Generates a shuffled deck of 52 unique cards."""
    ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    deck = [f"{rank} of {suit}" for rank in ranks for suit in suits]
    random.shuffle(deck)
    return deck

def print_deck(deck):
    """Prints the entire deck in a formatted manner."""
    for card in deck:
        print(card)

def deal(deck):
    """Deals cards into three columns and displays them."""
    play = [[], [], []]
    for i, card in enumerate(deck[:21]):
        play[i % 3].append(card)
    
    print("\n Column 0       Column 1       Column 2")
    print("======================================================")
    for row in range(7):
        print(f"{play[0][row]:<15} {play[1][row]:<15} {play[2][row]:<15}")
    return play

def pick_up(deck, play, column):
    """Picks up the selected column second."""
    order = [col for col in range(3) if col != column] + [column]
    deck[:21] = [card for col in order for card in play[col]]

def secret_card(deck):
    """Reveals the 11th card as the secret card."""
    print("\nFinding secret card...")
    for card in deck[:10]:
        print(card)
    print("\nYour secret card is:", deck[10])

def main():
    deck = build_deck()
    if input("Do you want to print the entire deck before playing? (y/n): ") == 'y':
        print_deck(deck)
    
    for _ in range(3):
        play = deal(deck)
        column = int(input("Which column is your card in? (0, 1, or 2): "))
        pick_up(deck, play, column)
    
    secret_card(deck)

if __name__ == "__main__":
    main()
