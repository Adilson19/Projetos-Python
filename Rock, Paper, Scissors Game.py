#   Rock, Paper, Scissors Game    
#   Importanto the random module to generate a random choice for the computer
import random
#   Define the choices for the game
choices = ['r', 'p', 's']
#   Generate a random choice for the computer
computer_choice = random.choice(choices)
def get_user_choice():
    while True:
        user_choice = input("Rock, Paper, or Scissors? (r/p/s): ").lower()
        if user_choice in choices:
            return user_choice 
        else:
            print("Invalid choice.")
            continue 
def display_choices(user_choice, computer_choice):
    print(f'You chose: {user_choice}')
    print(f'Computer chose: {computer_choice}')

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == 'r' and computer_choice == 's') or \
        (user_choice == 'p' and computer_choice == 'r') or \
        (user_choice == 's' and computer_choice == 'p'):
        print("You win!")
    else:
        print("Computer wins!")

def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choices(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)

        should_continue = input("Do you want to play again? (y/n): ").lower() == 'y'
        if should_continue == 'n':
            break
play_game()        