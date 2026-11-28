# CodeAlpha Python Programming Internship — Projects

This repository contains my completed tasks for the **CodeAlpha Python Programming Internship**.
Each project is a standalone console program written in plain Python 3 (no external libraries needed).

## Projects

| # | Project | Folder | Main file | Key concepts |
|---|---------|--------|-----------|--------------|
| 1 | Hangman Game | `CodeAlpha_HangmanGame` | `hangman.py` | `random`, `while` loop, `if-else`, strings, lists |
| 2 | Stock Portfolio Tracker | `CodeAlpha_StockPortfolioTracker` | `stock_tracker.py` | dictionary, input/output, arithmetic, file handling |
| 3 | Task Automation | `CodeAlpha_TaskAutomation` | `move_jpg_files.py` | `os`, `shutil`, file handling |
| 4 | Basic Chatbot | `CodeAlpha_BasicChatbot` | `chatbot.py` | `if-elif`, functions, loops, input/output |

## Requirements

- Python 3.8 or newer
- No third-party packages

## How to run

```bash
cd CodeAlpha_HangmanGame && python hangman.py
cd CodeAlpha_StockPortfolioTracker && python stock_tracker.py
cd CodeAlpha_TaskAutomation && python move_jpg_files.py
cd CodeAlpha_BasicChatbot && python chatbot.py
```

(Use `python3` instead of `python` on Linux/macOS if needed.)

---

## 1. Hangman Game

A text-based game where the player guesses a word one letter at a time.

- Picks a random word from a list of 5 predefined words
- Allows up to 6 incorrect guesses
- Shows the hidden word, the letters already guessed, and an ASCII gallows
- Rejects invalid or repeated guesses without penalty
- Offers to play again

## 2. Stock Portfolio Tracker

Calculates the total value of a stock portfolio.

- Prices come from a hardcoded dictionary (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`)
- The user enters stock names and quantities, then types `done`
- Displays a table with each holding's value and the total investment
- Optionally saves the result to `portfolio.txt` or `portfolio.csv`

**Example**

```
Stock name: AAPL
Quantity of AAPL: 10
Stock name: TSLA
Quantity of TSLA: 5
Stock name: done

Total investment:  $3050
```

## 3. Task Automation

Automates a small repetitive task: **moving all `.jpg` files from a folder into a new folder.**

- Asks for a source folder and a destination folder (created if it doesn't exist)
- Matches `.jpg` / `.jpeg` in any letter case
- Never overwrites: if a name already exists, the file is saved as `name_1.jpg`, `name_2.jpg`, ...
- Prints each file moved and a final count

## 4. Basic Chatbot

A simple rule-based chatbot.

| You type | Bot replies |
|----------|-------------|
| `hello` | Hi! |
| `how are you` | I'm fine, thanks! |
| `bye` | Goodbye! (exits) |

It also understands `hi`, `hey`, `what is your name`, `help`, `thanks`, `goodbye`, `exit` and `quit`, and gives a friendly fallback reply for anything else.

---

## Repository naming

Following CodeAlpha's guidelines, each project is uploaded as `CodeAlpha_ProjectName`
(e.g. `CodeAlpha_HangmanGame`).

## Author

Chandan — CodeAlpha Python Programming Intern
