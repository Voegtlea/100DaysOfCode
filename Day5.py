import random

fruits = ["apple", "beer", "pear", "somethingElse"]
for fruit in fruits:
    print(fruit)

scores = []
for i in range(20):
    randomNumber = random.randint(0,100)
    scores.append(randomNumber)

print(scores)
highScore = 0
for score in scores:
    if highScore == 0:
        highScore = score
    elif highScore < score:
        highScore = score

print(highScore)

#random password generator

lower_letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
upper_letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','^','&','*']

print("Set your password")

#passwordLength = int(input("How long do you want your password? (min 8, max 22)"))
numberLowerLetters = int(input("How many lowercase letters do you want? "))
numberUpperLetter = int(input("How many uppercase letters do you want?"))
numberNumbers = int(input("How many numbers do you want?"))
numberSymbols = int(input("How many symbols do you want?"))

passwordLength = numberLowerLetters + numberUpperLetter + numberNumbers + numberSymbols

finalPassword = ""
for i in range(numberLowerLetters):
    #index = random.randint(0,passwordLength)
    lowerIndex = random.randint(0,25)
    print("lower index: " , lowerIndex)
    lowerLetter = lower_letters[lowerIndex]
    finalPassword += lowerLetter

for i in range(numberUpperLetter):
    #index = random.randint(0,passwordLength)
    upperIndex = random.randint(0,25)
    print("upper index: " , upperIndex)
    upperLetter = upper_letters[upperIndex]
    finalPassword += upperLetter

for i in range(numberNumbers):
    #index = random.randint(0,passwordLength)
    numberIndex = random.randint(0,9)
    print("number index: " , numberIndex)
    number = numbers[numberIndex]
    finalPassword += number

for i in range(numberSymbols):
    #index = random.randint(0,passwordLength)
    symbolIndex = random.randint(0,7)
    print("symbol index: " , symbolIndex)
    symbol = symbols[symbolIndex]
    finalPassword += symbol

#random.choice(listorarray)

print(finalPassword)

XfinalPassword = list(finalPassword)
random.shuffle(XfinalPassword)
shuffledPassword = ''.join(XfinalPassword)

print(shuffledPassword)