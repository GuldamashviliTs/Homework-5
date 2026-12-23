# Task 1
number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial does not exist for negative numbers.")
else:
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i
    print(f"The factorial of {number} is {factorial}.")




# Task 2
import random

secret_number = random.randint(1, 100)
lives = 5

print("Welcome to the Guessing Game!")
print("I have chosen a number between 1 and 100.")

while lives > 0:
    print(f"\nLives remaining: {lives}")
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("Congratulations! You guessed the right number and won!")
        break
    elif secret_number > guess:
        print("The secret number is GREATER than your guess.")
    else:
        print("The secret number is LESS than your guess.")

    lives -= 1

if lives == 0:
    print(f"\nGame over! You lost. The secret number was {secret_number}.")



# Task 3
amount_due = 50
valid_bills = [5, 10, 20]

print(f"Amount due: {amount_due} GEL")

while amount_due > 0:
    bill = int(input("Insert a bill (5, 10, or 20 GEL): "))

    if bill not in valid_bills:
        print("Invalid bill. Please insert a valid bill (5, 10, or 20 GEL).")
        continue

    amount_due -= bill

    if amount_due > 0:
        print(f"Remaining amount due: {amount_due} GEL")

change = abs(amount_due)
print(f"\nPayment complete! Your change is: {change} GEL")