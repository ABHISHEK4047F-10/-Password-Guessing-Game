import random

Easy_Words = ["apple", "banana", "graps", "orange","train", "india","money",]
Medium_Words = ["python", "bottle","laptop","monkey","power","roses","home"]
Hard_Words =["elephant","horse","computer","monitor","wheelchair","door"]

print("welcome to the password guessing game")
print("choose the your level to play game: Easy, Medium, Hard")

level = input("enter the difficulty: ").lower()
if level == "Easy":
    secret = random.choice(Easy_Words)
elif level == "Medium":
    secret = random.choice(Medium_Words)
elif level == "Hard":
    secret = random.choice(Hard_Words)
else:
    print("Invalid choice .defaulting to easy level")
    secret = random.choice(Easy_Words)

Attempts = 0
print("\n guess the secret password") 

while True:
    guess = input ("Enter your guess ").lower().strip()
    attempts +=1

    if guess ==secret:
        print(f"congratulations! You Guessed it in {attempts} attempts.")
        break
    hint = ""

    for i in range (len (secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint +="_"

    print("Hint: ",hint)

print("Game over")           



'''----------------------------------------------------------------
import random

easy_words = ["apple", "banana", "grapes", "orange", "train", "india", "money"]
medium_words = ["python", "bottle", "laptop", "monkey", "power", "roses", "home"]
hard_words = ["elephant", "horse", "computer", "monitor", "wheelchair", "door"]

print("Welcome to the Password Guessing Game")
print("Choose your level: Easy, Medium, Hard")

level = input("Enter the difficulty: ").lower()

if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice. Defaulting to Easy level.")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower().strip()
    attempts += 1

    if guess == secret:
        print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
        break

    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += secret[i]
        else:
            hint += "_"

    print("Hint:", hint)

print("Game Over")'''
