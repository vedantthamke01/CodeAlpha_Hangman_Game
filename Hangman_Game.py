import random

Words = ["tiger", "apple", "orange", "python", "coding"]

secret_word = random.choice(Words)

guessed_letters = []
max_chances = 6

print("Welcome to Hangman!")
print("Word:", "_ " * len(secret_word))
print(f"You have {max_chances} chances.\n")

while max_chances > 0:
    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try a different letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        # Find ALL positions of the letter
        positions = [i + 1 for i, ch in enumerate(secret_word) if ch == guess]
        print(f"✓ Correct! '{guess}' is at position(s): {positions}")
    else:
        max_chances -= 1
        print(f"✗ Wrong! '{guess}' is not in the word. {max_chances} chances left.")

    # Display current word progress
    display = " ".join(ch if ch in guessed_letters else "_" for ch in secret_word)
    print(f"Word: {display}\n")

    # Check win condition
    if all(ch in guessed_letters for ch in secret_word):
        print(f"🎉 You won! The word was '{secret_word}'!")
        break
else:
    print(f"💀 You lost! The word was '{secret_word}'.")