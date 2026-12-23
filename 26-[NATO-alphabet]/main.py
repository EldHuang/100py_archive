#TODO 1. Create a dictionary in this format:
#{"A": "Alfa", "B": "Bravo"}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

import pandas

alphabet = pandas.DataFrame(pandas.read_csv("./nato_phonetic_alphabet.csv"))
alphabet = {row.letter:row.code for (index, row) in alphabet.iterrows()}

user_input = str(input("Input Characters >>> ")).upper()
user_output = [alphabet[letter] for letter in user_input]

print(user_output)
