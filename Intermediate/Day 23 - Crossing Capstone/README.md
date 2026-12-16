# Day 23 - Crossing Capstone

A turtle crossing game built with Python's `turtle` module. Guide the turtle across the screen while avoiding moving cars. Each successful crossing increases the level and makes every car move faster. A collision ends the game.

## Run

Requires Python 3 with Tk support and a graphical desktop. No third-party packages are needed.

From this folder, run:

```bash
python main.py
```

## Controls

| Key / action | Effect |
| --- | --- |
| Up arrow | Move the turtle up by 10 pixels |
| Click the window after game over | Close the game |

Keep the game window focused to use the keyboard. Close the window to quit during play. To play again after a collision, run the script again.

## Gameplay

- The game opens a 600 × 600 window, with the turtle starting at `(0, -280)` and the level starting at 1.
- Twenty cars begin at random positions and move from right to left. Cars that pass the left edge return to a random position on the right with a new vertical position.
- Moving beyond `y = 280` completes a crossing, returns the turtle to its starting position, and increases the level.
- Cars start at 5 pixels per game loop iteration. Each completed crossing adds 10 pixels to their movement distance. The loop pauses for 0.1 seconds per iteration.
- A distance of less than 20 pixels between the turtle and a car's center triggers `GAME OVER` and stops the game loop.

## Project files

- `main.py`: Sets up the screen, creates the cars, binds the keyboard, and handles the game loop, level progression, car recycling, and collision checks.
- `player.py`: Defines the `Player` class, upward movement, and starting-position reset.
- `car_manager.py`: Defines one car per `CarManager` instance, including its random color, movement, position reset, and speed increases.
- `scoreboard.py`: Displays the current level and the game-over message.

Concepts: object-oriented programming, `Turtle` inheritance, keyboard events, animation, randomization, collision detection, and game state management.
