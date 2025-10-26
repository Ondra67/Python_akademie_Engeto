"""
projekt_1.py: první projekt do Engeto Online Python Akademie

author: Ondrej Divacky
email: ondrej.divacky@gmail.com
"""

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

import sys
import string

uzivatele = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"    
}

username = str(input("Enter your username: \n"))
password = str(input("Enter your password: \n"))

if uzivatele.get(username) == password:
    print(f"Welcome to the app, {username}")
else:
    print("Unregistered user, terminating the program..")
    sys.exit()

print("We have 3 texts to be analyzed.")


text_number = input("Enter a number btw. 1 and 3 to select: \n")

if not text_number.isnumeric():
    print("Your input is not a number. Terminating the program.")  
    sys.exit() 
elif int(text_number) not in range(1, len(TEXTS) + 1):
    print("Text number out of range. Terminating the program.")
    sys.exit()
else:
    chosen_text = TEXTS[int(text_number) - 1].split()
    #print(f"There are {len(chosen_text)}  words in the selected text.")

    q_word = 0
    title_word = 0
    upper_word = 0
    lower_word = 0
    q_number = 0
    sum_number = 0
    freq = {}

    for word in chosen_text:
        no_dot_word = word.strip(string.punctuation)
    

        if no_dot_word:
            q_word += 1

        if no_dot_word.istitle():
            title_word += 1

        if no_dot_word.isupper() and no_dot_word.isalpha():    
            upper_word += 1

        if no_dot_word.islower():
            lower_word += 1

        if no_dot_word.isnumeric():
            q_number += 1

        if no_dot_word.isnumeric():
            sum_number += int(no_dot_word)

    print(f"There are {q_word} words in the selected text.")
    print(f"There are {title_word} titlecase words.")
    print(f"There are {upper_word} uppercase words.")
    print(f"There are {lower_word} lowercase words.")
    print(f"There are {q_number} numeric strings.")
    print(f"The sum of all the numbers is {sum_number}.")
    
    for word in chosen_text:
        no_dot_word = word.strip(string.punctuation)
        
        length_word = len(no_dot_word)
        if length_word not in freq:
            freq[length_word] = 1
        else:
            freq[length_word] += 1
    
    print(f"LEN|  OCCURRENCES  |NR")
    for length_word in sorted(freq.keys()):
        stars = ("*" * freq[length_word])
        
        print(f"{length_word: >3}|{stars: <13}|{freq[length_word]: >2}")
     
            