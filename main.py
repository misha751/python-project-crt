import random
print("Hangman is running!")

words = [
    "apple", "river", "mountain", "school", "friend",
    "family", "computer", "sunshine", "music", "garden",
    "library", "ocean", "butterfly", "bicycle", "window",
    "pencil", "teacher", "happiness", "adventure", "rainbow"
]

while True:
    chosen_word = random.choice(words)
    word_display = ["_" for _ in chosen_word]
    attempts = 6
    guessed_letters = []

    print("\nWelcome to Hangman!")
    print(f"The word has {len(chosen_word)} letters.")
    print(" ".join(word_display))
    print(f"You have {attempts} attempts left.")

    while attempts > 0 and "_" in word_display:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You've already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        if guess in chosen_word:
            for i in range(len(chosen_word)):
                if chosen_word[i] == guess:
                    word_display[i] = guess
            print("Good guess!")
        else:
            attempts -= 1
            print("Wrong guess!")

        print(" ".join(word_display))
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(f"Attempts left: {attempts}")

    if "_" not in word_display:
        print("\nCongratulations! You guessed the word: " + chosen_word)
    else:
        print("\nGame Over! The word was: " + chosen_word)

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != 'yes':
        break
