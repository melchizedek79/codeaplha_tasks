import random

# List of words for the game
words = ["python", "computer", "hangman", "programming", "science", "developer"]

# Choose a random word
word = random.choice(words)

# Variables
guessed_letters = []
tries = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")
print("You have", tries, "tries.\n")

# Game loop
while tries > 0:
    # Display word with blanks
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())

    # Check if player won
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Take input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only ONE letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    # Add guess to guessed letters
    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("✅ Good guess!\n")
    else:
        tries -= 1
        print("❌ Wrong guess! Tries left:", tries, "\n")

# If tries become 0
if tries == 0:
    print("😢 Game Over! The word was:", word)