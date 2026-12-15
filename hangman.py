import random

WORDS = ["python", "flask", "database", "function", "variable"]
MAX_WRONG = 6

word = random.choice(WORDS)
guessed = []
wrong = 0
def show_word(word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in word)
while wrong < MAX_WRONG:
    print("\nWord:", show_word(word, guessed))
    print(f"Wrong guesses left: {MAX_WRONG - wrong}")
    print("Guessed:", " ".join(sorted(guessed)))

    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed:
        print("You already guessed that.")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct!")
        if all(ch in guessed for ch in word):
            print("You won! The word was:", word)
            break
    else:
        wrong += 1
        print("Wrong!")
else:
    print("You lost! The word was:", word)