# Day 24 - Mail Merge

A Python script that creates personalized invitation letters from a shared template and a list of names. Each `[name]` placeholder is replaced with the guest's name, and the result is saved as a separate text file.

## Run

Requires Python 3. No third-party packages are needed.

From the **repository root**, run:

```powershell
python "Intermediate/Day 24 - Snake Game With High Score and Mail Merge/Mail Merge/main.py"
```

The script uses paths relative to the repository root. Keep the `Input` and `Output/ReadyToSend` folders in place; the script does not create missing directories.

## Customize the invitations

1. Edit `Input/Letters/starting_letter.txt` to set the invitation text. Use `[name]` wherever the guest's name should appear.
2. Edit `Input/Names/invited_names.txt`, placing one guest name on each line.
3. Run the script and open the generated letters in `Output/ReadyToSend`.

For example, a guest named `Zuko` produces `Output/ReadyToSend/Zuko_invite.txt`. Leading and trailing whitespace is removed from each name before the letter and filename are created.

Running the script again overwrites files with matching names. Files for guests removed from the input list remain in the output folder. The script creates local files; it does not send invitations.

## Project files

- `main.py`: Reads the template and names, replaces placeholders, and writes each invitation.
- `Input/Letters/starting_letter.txt`: Shared invitation template.
- `Input/Names/invited_names.txt`: Guest names, one per line.
- `Output/ReadyToSend/`: Generated invitation files named `<name>_invite.txt`.

Concepts: `with open(...)`, file modes, `read()`, `readlines()`, `strip()`, `replace()`, loops, and formatted filenames.
