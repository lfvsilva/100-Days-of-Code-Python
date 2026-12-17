# Day 24 - Snake Game With High Score

A Snake game built with Python's `turtle` module. Eat food to grow and earn points. Hitting a wall or the snake's body resets the round, while a high score is saved to a text file for future sessions.

## Run

Requires Python 3 with Tk support and a graphical desktop. No third-party packages are needed. The saved-data path currently uses Windows backslashes.

From the **repository root**, run:

```powershell
python "Intermediate/Day 24 - Snake Game With High Score and Mail Merge/Snake Game/main.py"
```

Keep `data.txt` in the Snake Game folder and ensure it contains a valid integer, such as `0`. The game reads this file at startup.

## Controls

| Key / action | Effect |
| --- | --- |
| Up arrow | Turn up |
| Down arrow | Turn down |
| Left arrow | Turn left |
| Right arrow | Turn right |
| Close the window | Quit the game |

Keep the game window focused to use the keyboard. The snake cannot turn directly into the opposite direction.

## Gameplay and high score

- The game opens a black 600 x 600 window with a three-segment snake.
- Eating food adds one point and one segment, then moves the food to a new position.
- A wall or body collision resets the score to zero and creates a new three-segment snake. Play continues automatically.
- On a collision, a score greater than the saved high score is written to `data.txt`.
- Closing the window during a round does not save that round's score. To reset the stored record manually, replace the contents of `data.txt` with `0` while the game is closed.

## Project files

- `main.py`: Sets up the window, keyboard bindings, game loop, and collision checks.
- `snake.py`: Creates, moves, grows, and resets the snake, hiding the old segments when a round ends.
- `food.py`: Creates the food and chooses new positions for it.
- `scoreboard.py`: Displays scores, loads the saved record, and writes a new record when a round ends.
- `data.txt`: Stores the high score between sessions.

Concepts: object-oriented programming, `Turtle` inheritance, keyboard events, animation, collision detection, and file persistence.
