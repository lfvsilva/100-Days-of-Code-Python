import pandas


# 1. Create a dictionary in this format:
RELATIVE_PATH = "Intermediate/Day 26 - NATO Alphabet/nato_phonetic_alphabet.csv"

nato_dict = {row.letter:row.code for (index, row) in pandas.read_csv(RELATIVE_PATH).iterrows()}

# 2. Create a list of the phonetic code words from a word that the user inputs.

user_word = input("Enter a word: ").upper()
print([nato_dict[letter] for letter in user_word])