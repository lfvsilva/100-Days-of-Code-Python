# Day 24 - Snake Game With High Score and Mail Merge

Two projects exploring how to read and write files with Python: a Snake game that saves its high score and a mail merge script that creates personalized invitations.

## Projects

| Project | Description | Documentation |
| --- | --- | --- |
| Snake Game | Eat food, grow the snake, and keep a high score between sessions. | [README](Snake%20Game/README.md) |
| Mail Merge | Replace a placeholder in a letter template for each invited guest. | [README](Mail%20Merge/README.md) |

## Run

Both projects use only the Python standard library. Snake also requires Tk support and a graphical desktop.

Run these commands from the **repository root**, since the scripts use file paths relative to that directory:

```powershell
python "Intermediate/Day 24 - Snake Game With High Score and Mail Merge/Snake Game/main.py"
```

```powershell
python "Intermediate/Day 24 - Snake Game With High Score and Mail Merge/Mail Merge/main.py"
```

The Snake game's saved-data path uses Windows backslashes, so its current implementation assumes Windows.

Concepts: file paths, context managers, reading and writing text files, persistent data, string replacement, and whitespace removal.
