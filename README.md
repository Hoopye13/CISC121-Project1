# CISC121-Project1
this is the repository for my final project
# Wordle at Home

**Demo Video:** [Watch the Video Demo Here](https://youtu.be/K0h3PkV2Vi0)

## Project Overview
**Wordle at Home** is a Python desktop recreation of the classic 5-letter word-guessing puzzle game, built using the **Pygame** library. Players have up to six attempts to guess a randomly selected 5-letter word from a local CSV dictionary, receiving instant visual tile feedback after each submitted row:
* **Green Tile:** Correct letter in the exact right position.
* **Yellow Tile:** Correct letter, but in the wrong position.
* **Gray Tile:** Letter is not in the target word.

## How to Run Locally

### Prerequisites
* Python 3.x
* `pygame` library

### Installation & Execution
1. Clone or download this repository so all files stay in the same directory:
   * `wordle.py` (main game script)
   * `five letter words.csv` (word bank)
   * `gray_block.png`, `yellow_block.png`, and `green_block.png` (tile graphics)
2. Install Pygame via terminal:
   ```bash
   pip install pygame

### Lessons Learned
* **Pygame Rendering & Live Input:** Much of the learning curve came from working with Pygame—specifically blitting grid squares onto the screen, updating tile colors dynamically, and rendering letters in real time as the user types (one of the biggest challenges of the project).
* **CSV Data & Word Comparison Logic:** Reading words from a CSV file, iterating through and organizing/sorting the word list, and comparing guesses against target words took extra care and problem-solving.

### Opportunities
* **Dedicated Replay Screen:** Add an end-of-round or replay screen so players clearly see that they can play again as many times as they want.
* **Expanded Word List & Custom Word Lengths:** Expand the word bank and generalize the logic into a function that supports different word lengths based on a chosen CSV file.
* **On-Screen Keyboard:** Add an interactive on-screen keyboard that marks or crosses out already-guessed letters, rather than relying solely on the physical computer keyboard.

### Wins
* **Completing the Build:** The biggest win is finishing the project and getting it to a solid, playable state. What looks like a simple daily game turned out to involve a lot more moving pieces than expected, and sticking with it through the challenge paid off.
