# Day 25 - Name the US States Game

A geography guessing game built with Turtle and pandas. Enter US state names to place them on a blank map, and export the states you still need to learn to a CSV file.

## Run

Requires Python 3.10+, pandas, and a graphical desktop with Tk support for Turtle.

Run these commands from the **repository root**, since the script uses paths relative to that directory:

```powershell
python -m pip install pandas
python "Intermediate/Day 25 - Name the US States Game/main.py"
```

## How to play

- Enter a state name in the dialog. Capitalization and surrounding spaces are normalized automatically.
- Correct guesses appear at their coordinates on the map, and the next dialog displays the current count.
- Unrecognized names are ignored, and the game prompts you again.
- Click **Cancel** to save the remaining states and end the guessing loop.
- Enter **Exit** to save the remaining states. In the current implementation, this keeps the guessing loop running; use Cancel to stop.

The loop finishes when the guessed-state list reaches 50 entries. Repeated correct guesses currently count again, so the counter can reach 50 before all unique states have been guessed.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Loads the data, handles guesses, writes labels, and exports missing states. |
| `50_states.csv` | State names and their `x` and `y` map coordinates. |
| `blank_states_img.gif` | Blank map used as the Turtle background shape. |
| `missing_states_to_learn.csv` | Generated study list containing unguessed states and their original pandas row indices. Overwritten each time the list is saved. |

## Concepts practiced

- Reading CSV files into a pandas DataFrame.
- Filtering rows and extracting individual coordinate values with `.item()`.
- Selecting unguessed states with `.isin()` and an inverted boolean mask.
- Writing a pandas Series to CSV with `.to_csv()`.
- Using Turtle dialogs, custom shapes, coordinates, and text labels.
- Normalizing input and tracking guesses with a list.
