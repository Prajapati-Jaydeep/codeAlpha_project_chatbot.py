import random

print("=" * 50)
print("🎮 WELCOME TO ADVANCED HANGMAN GAME 🎮")
print("=" * 50)

# -----------------------------
# LEVEL DATA
# -----------------------------

levels = {

    "1": {
        "name": "Easy",
        "score": 10,
        "lives": 8,
        "words": [
            ("cat", "A common pet animal"),
            ("dog", "Man's best friend"),
            ("book", "Used for reading"),
            ("pen", "Used for writing"),
            ("sun", "Gives us light")
        ]
    },

    "2": {
        "name": "Medium",
        "score": 20,
        "lives": 6,
        "words": [
            ("python", "Popular programming language"),
            ("college", "Place where students study"),
            ("coding", "Writing computer programs"),
            ("student", "Person who studies"),
            ("laptop", "Portable computer")
        ]
    },

    "3": {
        "name": "Hard",
        "score": 30,
        "lives": 5,
        "words": [
            ("programming", "Creating software using code"),
            ("artificial", "Related to AI"),
            ("development", "Process of building something"),
            ("entrepreneur", "Person who starts a business"),
            ("cybersecurity", "Protecting systems from attacks")
        ]
    }
}

# LEVEL SELECTION

print("\nChoose Difficulty Level:")
print("1. Easy")
print("2. Medium")
print("3. Hard")

choice = input("\nEnter Level (1/2/3): ")

if choice not in levels:
    print(" Invalid Choice!")
    exit()

selected_level = levels[choice]

# Random word choose
word, hint = random.choice(selected_level["words"])

# Game settings
lives = selected_level["lives"]
score = selected_level["score"]

# First letter reveal
guessed_letters = [word[0]]

hint_used = False

print("\n" + "=" * 50)
print(f" Level: {selected_level['name']}")
print(f" Hint: {hint}")
print(f" Lives: {lives}")
print("=" * 50)

# GAME LOOP

while lives > 0:

    display_word = ""

    for letter in word:

        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Win Condition
    if "_" not in display_word:
        print("\n CONGRATULATIONS!")
        print("You guessed the word correctly!")
        print(f" Score Earned: {score}")
        break

    guess = input(
        "\nEnter a letter (or type 'hint'): "
    ).lower()

    # Extra Hint Option
    if guess == "hint":

        if hint_used:
            print(" Hint already used!")

        else:
            lives -= 1
            hint_used = True

            print("\n EXTRA HINT:")
            print(f"The word contains {len(word)} letters.")
            print("One life deducted!")
            print("Remaining Lives:", lives)

        continue

    # Validate Input
    if len(guess) != 1:
        print(" Please enter only one letter.")
        continue

    # Already guessed
    if guess in guessed_letters:
        print(" Letter already guessed.")
        continue

    guessed_letters.append(guess)

    # Correct Guess
    if guess in word:
        print(" Correct Guess!")

    else:
        lives -= 1
        print(" Wrong Guess!")
        print(" Remaining Lives:", lives)

# GAME OVER

if lives == 0:
    print("\nGAME OVER!")
    print(f"The correct word was: {word}")