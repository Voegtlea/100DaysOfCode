def greet():
    print("Good morning")
    print("How's it going")
    print("weathers shit init")

greet()

def greet_with_name(name):
    print(f"hello {name}")
    print(f"How you do {name}")
    print(f"have i said your name enough {name}")

greet_with_name("bob the shit head")

# parameter - name of the variable used in the function
# argument - the actual data being passed
# for above, name is the parameter, "bob the shit head" is the argument

def greet_name_location(name, location):
    print(f"You're {name}, you are from {location}")

greet_name_location("Phil", "Williamsburg")
greet_name_location("Williamsburg", "Phil")

# these are called positional arguments, when called the data must be put into the function 
# in the correct order

def greet_name_location1(name, location):
    print(f"You're {name}, you are from {location}")

greet_name_location(name = "Phil",location = "Williamsburg")
greet_name_location(location = "Williamsburg", name = "Phil")

#these are called keyword arguments, when called the data is set equal to the variable


# CAESEAR CYPHER

alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z',
            'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
            '0','1','2','3','4','5','6','7','8','9',' ']

input_word = "" 
input_offset = 0
letter_index = 0
indexed_word = []
outdexed_word = []
outdexed_converted = []
outdexed_combined = ""

def convert_to_index(word, offset):
    for i in word:#converts letters to index numbers        
        try:
            letter_index = alphabet.index(i)
            indexed_word.append(letter_index)
        except ValueError:
            print("not Found")
   
    for j in range(len(indexed_word)):#converts indexed to cyphered index
        if indexed_word[j] + offset > 62:
            temp_index = 62 - indexed_word[j] + offset
            outdexed_word.append(temp_index)
        else:
            outdexed_word.append(indexed_word[j] + offset)


    for k in range(len(outdexed_word)):#convert cyphered index to letters
        outdexed_converted.append(alphabet[outdexed_word[k]])

    outdexed_combined = "".join(outdexed_converted)

    print(f"The cyphered word is {outdexed_combined}")




input_word = input("Choose a word or phrase that you want converted: ")
input_offset = int(input("How much do you want the letters shifted: "))


convert_to_index(input_word,input_offset)