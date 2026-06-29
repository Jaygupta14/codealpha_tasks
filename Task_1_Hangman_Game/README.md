# 🎮 Hangman Game (Python)

**CodeAlpha Internship – Python Programming Task 1**


A simple console-based **Hangman Game** developed using Python. The game randomly selects a word from a predefined list, and the player has to guess the word one letter at a time. The game validates user input, tracks incorrect guesses, and displays a summary once the game ends.

---

## 📌 Project Objective

The objective of this project is to build a simple Hangman game while practicing Python programming concepts such as:

- Variables
- Lists
- Loops
- Conditional Statements
- String Manipulation
- Random Module
- Input Validation

---

## ✨ Features

- 🎲 Randomly selects a word from a predefined list of 5 words.
- 🔤 Accepts only one alphabetical letter as input.
- ✅ Validates user input and rejects numbers, symbols, or multiple characters.
- ❤️ Gives the player **6 incorrect attempts**.
- 📌 Reveals correctly guessed letters in their respective positions.
- 📊 Displays the remaining attempts after each guess.
- 🏆 Shows a game summary with the secret word and final result.
- 💻 Completely console-based (no GUI required).

---

## 📋 Project Specifications

| Specification | Details |
|---------------|---------|
| Programming Language | Python |
| Word Source | Predefined List |
| Total Words | 5 |
| Maximum Incorrect Attempts | 6 |
| User Interface | Console |
| External Libraries | Random (Built-in) |

---

## 🛠️ Python Concepts Used

- **Random Module**
  - `random.choice()` to select a random word.

- **Lists**
  - Store predefined words.
  - Display hidden letters using `_`.

- **Loops**
  - `while` loop keeps the game running until the player wins or loses.

- **Conditional Statements**
  - Check whether the guessed letter exists in the secret word.

- **Input Validation**
  - Ensures the user enters only one alphabetical character using:
    - `len(guess) == 1`
    - `guess.isalpha()`

---

## 📁 Project Structure

```text
Hangman_Game/
│
├── hangman.py
└── README.md
```

---

## ⚙️ Requirements

- Python 3.x

---

## 🔍 Verify Python Installation

Open **Command Prompt** or **Terminal** and run:

```bash
python --version
```

Example Output:

```text
Python 3.13.2
```

---

## ▶️ How to Run

Navigate to the project folder and execute:

```bash
python hangman.py
```

---

## 🎮 Sample Output

```text
Word to guess: _ _ _ _ _
Attempts left: 6

Guess a letter: a

Good job! 'a' is in the word.

Word to guess: a _ _ _ _
Attempts left: 6

Guess a letter: z

Oops! 'z' is not in the word.

Attempts left: 5
```

### Winning

```text
--- Game Summary ---
The Secret Word was: apple
Your final guess layout: a p p l e
--------------------
🎉 Congratulations! You won the game!
```

### Losing

```text
--- Game Summary ---
The Secret Word was: orange
Your final guess layout: _ _ _ _ _ _
--------------------
💀 Game Over! You ran out of attempts. Better luck next time!
```

---

## 📚 Learning Outcomes

Through this project, I learned how to:

- Work with Python lists and strings.
- Generate random values using the `random` module.
- Implement loops and conditional logic.
- Validate user input effectively.
- Build an interactive command-line application.
- Track game state using variables.

---

## 🚀 Future Enhancements

- Prevent duplicate letter guesses.
- Add difficulty levels.
- Include ASCII Hangman graphics.
- Expand the word list.
- Add a replay option after each game.
- Keep score across multiple rounds.

---

## 👩‍💻 Author

**Jay Gupta**

**CodeAlpha Python Programming Internship**