import random

words = ["python", "computer", "programming", "internship", "developer"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("🎮 Welcome to Hangman Game!")

while wrong_guesses < max_attempts:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct Guess!")
    else:
        wrong_guesses += 1
        print(f"❌ Wrong Guess! Attempts Left: {max_attempts - wrong_guesses}")

        if wrong_guesses == 1:
            print(" O ")
        elif wrong_guesses == 2:
            print(" O \n | ")
        elif wrong_guesses == 3:
            print(" O \n/| ")
        elif wrong_guesses == 4:
            print(" O \n/|\\")
        elif wrong_guesses == 5:
            print(" O \n/|\\\n/ ")
        elif wrong_guesses == 6:
            print(" O \n/|\\\n/ \\")

if wrong_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The word was:", word)