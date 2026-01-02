import random

# Step 1: Generate a random number
secret_number = random.randint(1, 10)

attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have chosen a number between 1 and 10")

# Step 2 & 3: Loop for guessing
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    # Step 4: Compare and give hints
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        # Step 5: End game
        print(f"Congratulations! You guessed the number in {attempts} attempts.")
        break
