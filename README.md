# CISC121-Project1
this is the repository for my final project
# Wordle at Home

**Demo Video:** [Watch the Video Demo Here](YOUR_VIDEO_LINK_HERE)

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
