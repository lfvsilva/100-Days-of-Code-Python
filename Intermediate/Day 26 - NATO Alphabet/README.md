# Day 26 - NATO Alphabet

A terminal program that converts a word into a list of NATO phonetic code words. It loads the letter mappings from a CSV file using pandas.

## Run

Requires Python 3.10+ and pandas. Run these commands from the **repository root**, since the CSV path is relative to that directory:

```powershell
python -m pip install pandas
python "Intermediate/Day 26 - NATO Alphabet/main.py"
```

## Usage

Enter a word when prompted. The program converts it to uppercase, looks up each letter, prints the resulting list, and exits.

```text
Enter a word: cat
['Charlie', 'Alfa', 'Tango']
```

Use letters A-Z only. Spaces, digits, punctuation, and accented letters are not in the mapping and currently raise a `KeyError`.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Reads the CSV, builds the letter dictionary, and converts user input. |
| `nato_phonetic_alphabet.csv` | Contains the `letter` and `code` columns used for the phonetic mapping. |

## Concepts practiced

- Reading CSV data with `pandas.read_csv()`.
- Iterating over DataFrame rows with `.iterrows()`.
- Building a dictionary with a dictionary comprehension.
- Converting text to uppercase with `.upper()`.
- Creating a list with a list comprehension and dictionary lookups.
