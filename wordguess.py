import random

# Let's know the user first
name = input("Enter your name please: ")
print(f"{name}!! Welcome to Word Guessing Game")

# List of words
words = [
    'state', 'complete', 'physical', 'mental', 'social', 'wellbeing',
    'absence', 'disease', 'achieved', 'healthy', 'habits', 'balanced',
    'nutrition', 'regular', 'exercise', 'sufficient', 'sleep', 'stress',
    'management', 'avoiding', 'harmful', 'substances', 'optimal', 'bodily',
    'function'
]

# Pick a random word
word = random.choice(words)

# Number of turns
turn = 12

# Store guessed letters
guesses = ""

print("\nGuess the word:")

while turn > 0:
    failed = 0

    for char in word:
        if char in guesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            failed += 1

    print()  # new line

    # If no characters failed, player wins
    if failed == 0:
        print("\n🎉 You Win!")
        print("The word was:", word)
        break

    # Ask for a new guess
    guess = input("Guess a character: ").lower()
    guesses += guess

    # If wrong guess
    if guess not in word:
        turn -= 1
        print("❌ Wrong!")
        print("You have", turn, "guesses left")

        if turn == 0:
            print("\n😢 You Lose")
            print("The word was:", word)
