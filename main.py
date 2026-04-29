import random

def get_computer_pick():
    """Generates a random choice for the computer."""
    options = ["Stone", "Paper", "Scissors"]
    return random.choice(options)

def determine_winner(user, computer):
    """Logic to decide the winner of the round."""
    if user == computer:
        return "It's a tie!"
    
    # Winning conditions for the user
    if (user == "Stone" and computer == "Scissors") or \
       (user == "Paper" and computer == "Stone") or \
       (user == "Scissors" and computer == "Paper"):
        return "You win! 🎉"
    else:
        return "Computer wins! 🤖"



def play_game():
    """Main menu-driven system."""
    print("--- Welcome to Stone-Paper-Scissors ---")
    
    while True:
        print("\nMENU:")
        print("1. Play Round")
        print("2. Exit")
        print("3. View Score")
        
        choice = input("Enter your choice (1 or 2): ")
        
        if choice == '1':
            print("\nChoose your weapon:")
            print("Options: Stone, Paper, Scissors")
            user_pick = input("Your choice: ").capitalize()
            
            if user_pick not in ["Stone", "Paper", "Scissors"]:
                print("Invalid input! Please type Stone, Paper, or Scissors.")
                continue
            
            comp_pick = get_computer_pick()
            print(f"Computer chose: {comp_pick}")
            
            result = determine_winner(user_pick, comp_pick)
            print(result)
            
        elif choice == '2':
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("Invalid choice, try again.")

# Run the game
if __name__ == "__main__":
    play_game()