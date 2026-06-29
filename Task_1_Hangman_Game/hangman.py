import random

# 1. Our small list of 5 predefined words
word_list = ["apple", "banana", "orange", "grape", "lemon"]

# 2. The computer randomly picks one word from the list
secret_word = random.choice(word_list)

# (Optional Debug Line - Kept safely commented out for submission)
# print("Temporary Cheat - The secret word is:", secret_word)

# 3. Create a list of blanks matching the word length
word_display = ["_"] * len(secret_word)

# 4. Initialize the player's attempts/lives
attempts = 6

# 5. The Core Game Engine
while attempts > 0 and "_" in word_display:
    print("\nWord to guess:", " ".join(word_display))
    print(f"Attempts left: {attempts}")
    
    # --- INPUT VALIDATION LOOP ---
    while True:
        guess = input("Guess a letter: ").lower()
        
        # Check if the input is exactly 1 character AND a valid alphabet letter
        if len(guess) == 1 and guess.isalpha():
            break  # Input is valid! Break out of the validation loop.
        else:
            print("❌ Invalid input! Please enter exactly ONE alphabetical letter (A-Z).")
    # -----------------------------
            
    # 6. Check if the valid letter is in the secret word
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
        
        # Reveal the correctly guessed letter positions
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                word_display[index] = guess
    else:
        print(f"Oops! '{guess}' is not in the word.")
        attempts -= 1  # Deduct 1 life for an incorrect guess

# --- STEP 6: POST-GAME SUMMARY & DECLARATION ---

print("\n--- Game Summary ---")
print(f"The Secret Word was: {secret_word}")
print(f"Your final guess layout: {' '.join(word_display)}")
print("--------------------")

# Win or Loss checking
if "_" not in word_display:
    print(f"🎉 Congratulations! You won the game!")
else:
    print(f"💀 Game Over! You ran out of attempts. Better luck next time!")