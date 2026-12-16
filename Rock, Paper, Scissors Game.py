#   Rock, Paper, Scissors Game    
#   Importanto the random module to generate a random choice for the computer
import random
#   Define the choices for the game
choices = ['r', 'p', 's']
#   Generate a random choice for the computer
computer_choice = random.choice(choices)
while True:
#   Get the user's choice
    input_choice = input("Rock, Paper, or Scissors? (r/p/s): ").lower()
#   Print the user's choice and the computer's choice
    print(f"You chose: {input_choice}")
    print(f"Computer chose: {computer_choice}")
#   Check if the user's choice is valid
    if input_choice not in choices:
        print("Invalid choice. Please choose 'r', 'p', or 's'.")
        continue
    else:
        if input_choice == computer_choice:
            print("It's a tie!")
        elif (input_choice == 'r' and computer_choice == 's') or \
            (input_choice == 'p' and computer_choice == 'r') or \
            (input_choice == 's' and computer_choice == 'p'):
            print("You win!")
        else:
            print("Computer wins!")
        should_continue = input("Do you want to play again? (y/n): ").lower() == 'y'
        if should_continue == 'n':
            break