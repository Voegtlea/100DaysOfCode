""" HANGMAN ****************
* start
* word is selected (could make this predetermined)
* enter selection gameplay loop
* display the blank spaces of the word
* player selects letter
* letter gets checked against the word
* if spot/spots match - reveal the letters
"""


def word_selector():
    all_letters = False
    while not all_letters:
        word_input = input("Please select a single word. Do not use numbers or symbols: ").lower()
        if not word_input.isalpha():
            print("This word is not acceptable.")
        elif word_input.isalpha():
            all_letters = True 
            return word_input

def player_selection():
    is_a_letter = False
    while not is_a_letter:
        letter_input = input("Please select a single letter. Do not use numbers or symbols: ").lower()
        if not letter_input.isalpha():
            print("This letter is not acceptable.")
        elif len(letter_input) != 1:
            print("This is more than 1 letter.")
        elif letter_input.isalpha():
            is_a_letter = True 
            return letter_input

def check_the_letter():
    letter_is_there = False
    char_list = list(target_word)
    for i in range(len(char_list)): 
        if char_list[i] == target_letter:
            target_word_list[i] = target_letter
            letter_is_there = True
    return letter_is_there
        
def update_gallows():
    print("update gallows")
    if len(body_parts) == 0:
        body_parts.append("head")
    elif len(body_parts) == 1:
        body_parts.append("body")
    elif len(body_parts) == 2:
        body_parts.append("right arm")
    elif len(body_parts) == 3:
        body_parts.append("left arm")
    elif len(body_parts) == 4:
        body_parts.append("right leg")
    elif len(body_parts) == 5:
        body_parts.append("left leg")
    else:
        print("potato")
    print_gallows()

def print_gallows():
    print("GALLOWS")
    print(body_parts)

def check_if_over():
    if_over = False
    print("check if over")
    if len(body_parts) >= 6:
        if_over = True
    return if_over

def check_if_complete():
    if_complete = False
    print("check if complete")
    print(target_word_guessed)
    if target_word_guessed.isalpha():
        if_complete = True
    return if_complete


target_word = word_selector()
target_word_list = []
letter_is_there = False
if_over = False
if_complete = False
body_parts = []
for i in range(len(target_word)):
    target_word_list.append('_')
target_word_guessed = ''.join(target_word_list)

game_on = True
while game_on:    
    print("Guess a letter.")
    print(target_word_guessed)
    print_gallows()
    target_letter = player_selection()
    letter_is_there = check_the_letter()
    if letter_is_there:
        print("Good guess.")
        target_word_guessed = ''.join(target_word_list)
        if_complete = check_if_complete()
    else:
        update_gallows()
        if_over = check_if_over()

    if if_complete:
        print(f"Well done the word is: {target_word_guessed}")
        game_on = False
    elif if_over:
        print("He's dead Jim.")
        print_gallows()
        game_on = False

    
    letter_is_there = False

