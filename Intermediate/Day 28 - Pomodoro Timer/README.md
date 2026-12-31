# Day 28 - Pomodoro Timer

A Tkinter countdown timer that alternates work sessions and breaks. The interface displays the remaining time over a tomato image, changes the label color for each session type, and tracks progress with check marks.

## Run

Requires Python 3.10+ with Tkinter available and a graphical environment. No third-party packages are required. Run this command from the **repository root** so the relative path to `tomato.png` resolves correctly:

```powershell
python "Intermediate/Day 28 - Pomodoro Timer/main.py"
```

## Usage

1. Click **Start** once to begin a work session.
2. Watch the countdown in `MM:SS` format. The timer automatically starts the next session when it reaches zero.
3. Work sessions use a green **Work** label. Short breaks use a pink **Break** label, and the long break uses red.
4. Click **Reset** while the timer is running to cancel the countdown, clear the check marks, reset the session counter, and restore `00:00`.

The durations are configured near the top of `main.py`:

| Constant | Current value | Duration |
| --- | --- | --- |
| `WORK_MIN` | `0.1` | 6 seconds |
| `SHORT_BREAK_MIN` | `5` | 5 minutes |
| `LONG_BREAK_MIN` | `20` | 20 minutes |

The current work duration is useful for quickly trying the timer. Set `WORK_MIN = 25` for a 25-minute work session.

## Current behavior and limitations

- Odd-numbered sessions are work sessions. Session 8 is a long break, following the fourth work session; other even-numbered sessions are short breaks. The long break currently occurs only at session 8 because the condition uses `reps == 8`.
- Check marks are updated using `reps // 2` when a session ends, so each new mark appears after a break finishes.
- Clicking **Start** repeatedly can create overlapping countdowns. Start once, then use Reset before starting again.
- Reset before the first Start calls `after_cancel(None)`, which raises a callback error.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Builds the interface, selects sessions, schedules countdown updates, and resets the timer. |
| `tomato.png` | Background image displayed on the timer canvas. |

## Concepts practiced

- Building a Tkinter interface with `Canvas`, `Label`, and `Button` widgets.
- Displaying an image with `PhotoImage` and keeping its reference available.
- Positioning widgets with the `grid()` layout manager.
- Scheduling callbacks with `window.after()` and cancelling them with `after_cancel()`.
- Tracking session state with global variables and selecting sessions using modulo arithmetic.
- Splitting seconds into minutes and seconds with `divmod()` and formatting with f-strings.
- Updating canvas text with `.itemconfig()` and widget properties with `.config()`.
