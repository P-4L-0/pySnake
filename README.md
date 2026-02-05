# Snake Game in Python

A simple implementation of the classic Snake game using the `pygame` library.

## Features
- Classic snake movement and growth.
- Score tracking (Current, Last, and All-time Best).
- Persistent scores saved in `scores.txt`.
- Game over screen with restart and quit options.

## Installation
1. Ensure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play
Run the `snake.py` script:
```bash
python snake.py
```
- Use **W, A, S, D** to move the snake (W: Up, A: Left, S: Down, D: Right).
- Eat the **red food** to grow and increase your score.
- Don't hit the walls or yourself!
- Press **R** to restart after a game over, or **Q** to quit.
