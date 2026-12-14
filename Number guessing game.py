#   Generate a random number between 1 and 100
import random
number = random.randint(1, 100)
#   Ask the user to guess the number
#   If the guess is too low, print "Too low!"
#   If the guess is too high, print "Too high!"
#   If the guess is correct, print "Correct!" and end the game
while True:
    try:
        guess = int(input('Guess the number (1-100): '))
        if guess < number:
            print('Too low!')
        elif guess > number:
            print('Too high!')
        else:
            print('Correct!')
            break
    except ValueError:
        print('Invalid input. Please enter a number between 1 and 100.')