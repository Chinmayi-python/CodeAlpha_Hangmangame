import random

words = ["python", "apple", "mouse", "table", "chair"] # 5 predefined words
word = random.choice(words)
guessed = ["_"] * len(word)
wrong_guesses = 0
max_wrong = 6
used_letters = []

print("🎮 Welcome to Hangman!")
print("Guess the word. You get 6 wrong guesses.\n")

while wrong_guesses < max_wrong and "_" in guessed:
    print("Word:", " ".join(guessed))
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
    print(f"Used letters: {', '.join(used_letters) if used_letters else 'None'}")

    guess = input("Enter a letter: ").lower()

    if len(guess)!= 1 or not guess.isalpha():
        print("Enter only 1 letter a-z\n")
        continue
    if guess in used_letters:
        print("You already used that letter\n")
        continue

    used_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("Good guess!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

if "_" not in guessed:
    print(f"🎉 You won! The word was: {word}")
else:
    print(f"💀 Game over! The word was: {word}")