# 🧩 Crossword Duel — 2-Player Kids Puzzle Game!

A fun turn-based crossword puzzle game for kids! **Player 1** solves **Across** (horizontal) clues while **Player 2** tackles **Down** (vertical) clues. Take turns, use hints, and see who scores the most points!

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎮 How It Works

The game generates a fun randomized crossword puzzle from a kid-friendly word bank of **130+ words** covering animals, food, nature, everyday objects, colors, and fun activities. Players take turns selecting clues and typing answers to fill in the grid.

### Players

| Player | Direction | Color | Role |
|--------|-----------|-------|------|
| **Player 1** | ➡️ Across (Horizontal) | 🟡 Sunny Yellow | Solves all horizontal words |
| **Player 2** | ⬇️ Down (Vertical) | 🔵 Sky Blue | Solves all vertical words |

### Difficulty Levels

| Level | Words | What Changes |
|-------|-------|--------------|
| 🟢 **Easy** | 5–6 words | Smaller puzzle, you get to try again if wrong |
| 🟡 **Medium** | 8–9 words | Bigger puzzle, turns switch on wrong answers |
| 🔴 **Hard** | 10–12 words | Biggest puzzle, turns switch on wrong answers |

---

## 🕹️ How to Play

1. **Pick a difficulty** on the start screen
2. **Player 1 goes first** — click on a yellow (Across) clue from the side panel
3. **Read the clue** — it appears at the bottom with the first letter as a bonus hint!
4. **Type your guess** in the box and press **Enter** or click **Submit**
5. **If correct** → The word turns green and you score 10 points! 🎉
6. **If wrong** → Cells flash red. On Easy mode you get to try again; on Medium/Hard the turn switches
7. **Use hints** → Click 💡 Hint to reveal one letter (3 per player per game)
8. **Skip** → Pass your turn if you're stuck
9. **Win** → When all words are solved, the player with the most points wins!

### Scoring

| Action | Points |
|--------|--------|
| ✅ Correct answer | +10 |
| ❌ Wrong answer | -1 |
| 💡 Using a hint | Free! |
| ⏭️ Skipping | Free! |

---

## 🚀 Getting Started

### What You Need

- **Python 3.8 or newer** (Tkinter comes built-in with Python!)

### How to Run

```bash
python crossword_game.py
```

That's it! No extra downloads needed. The game uses only Python's built-in libraries.

---

## 🖥️ What the Game Looks Like

```
┌──────────────────────────────────────────────────────────────┐
│  ⭐ PLAYER 1 (Across)   ⭐ PLAYER 1's TURN!   PLAYER 2     │
│     Score: 20                                   Score: 10   │
├──────────────────────────────┬───────────────────────────────┤
│                              │ ➡️  ACROSS (Player 1)         │
│   ┌───┬───┬───┬───┬───┐     │  1. A fluffy pet that says    │
│   │ 1 │   │   │   │   │     │     meow (3 letters)          │
│   ├───┼───┼───┼───┼───┤     │  3. You blow out candles on   │
│   │   │ 2 │   │   │   │     │     this at a birthday (4)    │
│   ├───┼───┼───┤   │   │     │                               │
│   │   │   │   │   │   │     │ ⬇️  DOWN (Player 2)            │
│   └───┴───┴───┴───┴───┘     │  1. The bright yellow star    │
│                              │     in the sky (3 letters)    │
│      CROSSWORD GRID          │  2. A pet that wags its tail  │
│                              │     and barks (3 letters)     │
├──────────────────────────────────────────────────────────────┤
│  🔶 1-ACROSS: A fluffy pet  •  3 letters, starts with 'C'   │
│  Your guess: [CAT       ] [Submit] [💡Hint(3)] [Skip] [New] │
└──────────────────────────────────────────────────────────────┘
```

---

## 💡 Hint System

Each player gets **3 hints** per game:

- Click 💡 **Hint** to reveal one random letter in the selected word
- The letter flashes purple on the grid so you can see it
- Hints are **free** — no points lost!
- Each player has their own hints (Player 1's hints don't affect Player 2)

**Bonus:** When you select a clue, the **first letter** of the answer is always shown at the bottom — no hint needed!

---

## 🧸 Word Categories

The game has **130+ kid-friendly words** across these fun categories:

| Category | Examples |
|----------|---------|
| 🐾 **Animals** | CAT, DOG, FROG, PANDA, WHALE, BUNNY, SHARK, KOALA |
| 🍎 **Food & Drinks** | PIZZA, CAKE, TACO, APPLE, CANDY, JUICE, PASTA |
| 🌍 **Nature** | SUN, MOON, RAIN, SNOW, CLOUD, OCEAN, STORM |
| 🏠 **Everyday Things** | BALL, BOOK, BIKE, TRAIN, ROBOT, CLOCK, SLIDE |
| 🎨 **Colors & Fun** | RED, BLUE, GOLD, GAME, MAGIC, DANCE, HAPPY |

All clues are written in simple, fun language that kids can understand!

---

## 📁 Files

```
crossword_game.py   ← The game (run this!)
README.md           ← You're reading this
```

---

## 🎨 Features

- 🌈 **Bright, colorful UI** designed for kids
- 🎲 **Random puzzles** — every game is different!
- ✨ **Visual feedback** — cells flash green (correct) or red (wrong)
- 🔤 **First-letter hints** shown automatically when you pick a clue
- 💡 **3 bonus hints** per player to reveal letters
- 🟢 **Easy mode** lets kids try again on wrong answers
- 🔢 **Numbered clues** like a real newspaper crossword
- 🖱️ **Click to play** — click clues or grid cells to navigate

---

## ⚙️ For Parents & Teachers

The game is designed to help kids with:

- **Vocabulary building** — learning word meanings through clues
- **Spelling practice** — typing out full words correctly
- **Reading comprehension** — understanding clue descriptions
- **Turn-taking & sportsmanship** — playing fairly with a friend
- **Problem solving** — using hints strategically

The word bank covers age-appropriate topics with no adult content. All clues use simple, descriptive language.

---

## 📜 License

MIT License — free to use, share, and modify!

---

*Built with Python & Tkinter. Have fun puzzling!* 🎉🧩
