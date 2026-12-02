"Started on Dec 1, 2026"
"Author: Aleksandar Vaskovic"
"Worlde Game via Python version 3.14.7"

#Imports
from random import randint

#Loading words from the file
load_words = open("words.txt", "r").read().splitlines()
#print(load_words)

#Get random index and select a word from the list
random_index = randint(0, len(load_words) - 1)
pick_secret = load_words[random_index]
print(pick_secret)

# Get word from user
get_guess = input("Enter your guess: ")

#Sets string to lowercase and strips \n and whitespace from the string
guess = get_guess.lower().strip()

def check_guess(guess, pick_secret):
    results = []
    for i in range(len(guess)):
        if guess[i] == pick_secret[i]:
            results.append("🟩")
        elif guess[i] in pick_secret:
            results.append("🟨")
        else:
            results.append("⬛")
    return results

count = 0

for attempt in range(6):
    count += 1
    guess = input("Enter your guess: ").lower().strip()
    
    if len(guess) != 5:
        print("Please enter a 5-letter word.")
        continue
    
    if not guess.isalpha():
        print("Please enter a valid word.")
        continue
    
    if " " in guess:
        print("Please enter a valid word.")
        continue
    
    result = check_guess(guess, pick_secret)
    print(result)
    
    if guess == pick_secret:
        print(f"Congratulations! You've guessed the word '{pick_secret}' in {count} attempts.")
        break
else:
    print(f"Sorry, you've used all your attempts. The word was '{pick_secret}'.")