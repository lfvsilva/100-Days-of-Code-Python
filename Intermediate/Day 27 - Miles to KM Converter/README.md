# Day 27 - Miles to KM Converter

A graphical application that converts miles to kilometers using Tkinter. Enter a distance in miles and click **Calculate** to display the result.

## Run

Requires Python 3.10+ with Tkinter available and a graphical environment. No third-party packages are required. Run this command from the **repository root**:

```powershell
python "Intermediate/Day 27 - Miles to KM Converter/main.py"
```

## Usage

1. Enter a number in the field next to **Miles**.
2. Click **Calculate**.
3. Read the converted distance next to **Km**. Change the input and calculate again as needed.

The conversion uses `kilometers = miles * 1.60934`. For example, `5` miles produces `8.0467` kilometers. Results are displayed without explicit rounding.

Use a period for decimal values, such as `2.5`. Empty or nonnumeric input currently raises a `ValueError` in the button callback; the interface does not display a validation message.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Builds the Tkinter interface and converts the entered distance when Calculate is clicked. |

## Concepts practiced

- Creating a window with `tkinter.Tk()`.
- Using `Entry`, `Label`, and `Button` widgets.
- Arranging widgets with the `grid()` layout manager.
- Configuring window padding and minimum size.
- Connecting a button to a callback with `command`.
- Reading input with `.get()` and converting it with `float()`.
- Updating a label with `.config()`.
- Keeping the interface active with `.mainloop()`.
