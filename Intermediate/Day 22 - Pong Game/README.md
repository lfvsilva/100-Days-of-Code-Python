# Day 22 - Pong Game

A two-player Pong game built with Python's `turtle` module. Hit the ball with your paddle to keep the rally going. Each paddle hit increases the ball's speed; missing the ball awards a point to the other player and resets the ball to the center at its starting speed.

## Run

Requires Python 3 with Tk support and a graphical desktop. No third-party packages are needed.

From this folder, run:

```bash
python main.py
```

## Controls

| Player | Move up | Move down |
| --- | --- | --- |
| Left paddle | W | S |
| Right paddle | Up arrow | Down arrow |

Keep the game window focused to use the controls. Close the window to quit. There is no score limit.

## Project files

- `main.py`: Sets up the screen, keyboard controls, game loop, collisions, and scoring.
- `padle.py`: Defines the `Paddle` class and paddle movement.
- `ball.py`: Handles ball movement, bouncing, speed, and position resets.
- `scoreboard.py`: Tracks and displays both players' scores.

Concepts: object-oriented programming, `Turtle` inheritance, keyboard events, animation, collision detection, and state management.
