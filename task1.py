import random
words = ["python", "apple", "tiger", "chair", "plane"]
word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print("🎯 Welcome to Hangman!")
print("Guess the word one letter at a time.")
while incorrect_guesses < max_incorrect:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_incorrect - incorrect_guesses)
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break
    guess = input("Enter a letter: ").lower()
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)
    if guess in word:
        print("✅ Correct guess!")
    else:
        print("❌ Wrong guess!")
        incorrect_guesses += 1
if incorrect_guesses == max_incorrect:
    print("\n💀 Game Over! The word was:", word)
