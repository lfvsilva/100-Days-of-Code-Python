# Day 29 - Password Manager

A Tkinter application for generating passwords and saving website credentials to a local text file. It reuses the Day 5 password generator and copies generated passwords to the clipboard with `pyperclip`.

## Run

Requires Python 3.10+ with Tkinter available and a graphical environment. Install the clipboard dependency:

```powershell
python -m pip install pyperclip
```

Run this command from the **repository root** so the relative paths to `logo.png` and `data.txt` resolve correctly:

```powershell
python "Intermediate/Day 29 - Password Manager/main.py"
```

## Usage

1. Enter the website name. The website field receives focus when the application opens.
2. Enter an email or username, replacing the prefilled dummy email if needed.
3. Type a password or click **Generate Password** to fill the password field and copy the generated value to the clipboard.
4. Click **Add**. Empty fields display an error; otherwise, a dialog asks you to confirm the entered details.
5. Confirm to append the credentials to `data.txt`. The website and password fields are cleared, and the email field returns to its default value. Cancelling leaves the fields unchanged.

## Password generation and storage

- Each generated password contains 8–10 letters, 2–4 symbols, and 2–4 digits, for a total of 12–18 characters. The characters are shuffled before being joined into a string.
- Saving strips leading and trailing whitespace from all three fields.
- Credentials are appended as one line per entry: `website | email | password`. The file is created on the first confirmed save if it does not exist.
- Passwords are visible in the interface and confirmation dialog, and stored in plain text. This is an educational project; use dummy credentials when trying it.
- The app saves entries but does not provide searching, editing, or deletion. The generator uses Python's `random` module.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Builds the interface, handles clipboard copying, validates fields, confirms saves, and appends credentials. |
| `password_generator.py` | Generates a shuffled password using letters, symbols, and digits. |
| `logo.png` | Lock image displayed on the canvas. |
| `data.txt` | Local credential records written by the application. |

## Concepts practiced

- Building a Tkinter interface with `Canvas`, `Label`, `Entry`, and `Button` widgets.
- Aligning widgets with `grid()`, `columnspan`, `sticky`, and padding.
- Displaying an image with `PhotoImage` and setting initial input focus.
- Reading, inserting, and clearing entry values.
- Validating input and using `messagebox` error and confirmation dialogs.
- Reusing a function from a local module and copying text with `pyperclip`.
- Selecting random characters, shuffling a list, and joining it into a string.
- Appending records to a text file using a context manager.
