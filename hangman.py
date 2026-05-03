import random

# Word list
words = ["python", "computer", "science", "programming", "hangman"]

# Choose random word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("🎮 Welcome to Hangman Game!")

# Game loop
while attempts > 0:
    display = ""

    # Show guessed letters
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display.strip())

    # Check win condition
    if "_" not in display:
        print("🎉 You Win!")
        break

    # User input
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ Already guessed!")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong
    if guess in word:
        print("✅ Correct!")
    else:
        attempts -= 1
        print(f"❌ Wrong! Attempts left: {attempts}")

# Game over
if attempts == 0:
    print(f"💀 Game Over! The word was '{word}'")