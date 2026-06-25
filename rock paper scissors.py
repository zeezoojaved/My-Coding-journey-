import random

def game_rock_paper_scissors():
    # The valid options for the game
    options = ["rock", "paper", "scissors"]
    
    # Get the user's choice and make it lowercase to avoid errors
    user_choice = input("Enter rock, paper, or scissors: ").lower()
    
    # Check if the user entered a valid option
    if user_choice not in options:
        print("Invalid choice! Please restart and type rock, paper, or scissors.")
        return
        
    # The computer picks a random option
    computer_choice = random.choice(options)
    
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}\n")
    
    # Determine the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == "rock" and computer_choice == "scissors":
        print("You win! Rock smashes scissors.")
    elif user_choice == "paper" and computer_choice == "rock":
        print("You win! Paper covers rock.")
    elif user_choice == "scissors" and computer_choice == "paper":
        print("You win! Scissors cut paper.")
    else:
        # If it's not a tie and you didn't win, the computer wins
        print("You lose! Better luck next time.")

# Start the game
game_rock_paper_scissors()