import pandas

from pathlib import Path

csv_path = Path(__file__).resolve().parent / "nato_phonetic_alphabet.csv"
df = pandas.read_csv(csv_path)

csv_dict = {row.letter: row.code for (n, row) in df.iterrows()}

def generate_phonetic():
    word = input("write any word here :").upper()
    try:
        words_letter = [csv_dict[letter] for letter in word]
    except KeyError:
        print("Sorry, only letters in the alphabet please.")
        generate_phonetic()  
    else:
        print(words_letter)

generate_phonetic()