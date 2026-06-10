# 🎮 Hangman Game

A classic **Hangman** word-guessing game built in Python. Guess the hidden word one letter at a time before you run out of chances!

---

## 📸 Gameplay Preview

```
Welcome to Hangman!
Word: _ _ _ _ _ _
You have 6 chances.

Enter a letter: o
✓ Correct! 'o' is at position(s): [1]
Word: o _ _ _ _ _

Enter a letter: x
✗ Wrong! 'x' is not in the word. 5 chances left.
Word: o _ _ _ _ _

Enter a letter: r
✓ Correct! 'r' is at position(s): [1]
Word: o r _ _ _ _
```

---

## ✨ Features

- 🎲 **Random word selection** from a built-in word list
- ✅ **Input validation** — rejects non-letters, multi-character input, and duplicate guesses
- 📍 **Position tracking** — shows all positions of a correctly guessed letter (handles duplicates)
- 📊 **Live word progress** — displays the word with blanks filling in as you guess
- 🏆 **Win/Loss detection** — clear endgame feedback
- 🔄 **6 chances** to guess the word before game over

---

## 🛠️ Requirements

- **Python 3.6+** (uses f-strings)
- No external dependencies — uses only the built-in `random` module

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/vedantthamke01/Hangman_Game.git
cd Hangman_Game

# Run the game
python3 Hangman_Game.py
```

---

## 📁 Project Structure

```
Hangman_Game/
├── Hangman_Game.py   # Main game script
└── README.md         # Project documentation
```

---

## 🎯 Game Rules

1. A random word is selected and displayed as underscores (`_`)
2. Enter **one letter** at a time
3. **Correct guess** → letter is revealed at all its positions
4. **Wrong guess** → you lose 1 of your 6 chances
5. **Win** → reveal all letters before chances hit 0
6. **Lose** → run out of chances, the word is revealed

---

## 🔮 Future Improvements

- [ ] Add ASCII art for hangman stages
- [ ] Expand word list or load from external file
- [ ] Add difficulty levels (easy / medium / hard)
- [ ] Track score across multiple rounds
- [ ] Add hint system

---

## 👤 Author

**Vedant Thamke** — [GitHub](https://github.com/vedantthamke01)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
# CodeAlpha_Hangman_Game
