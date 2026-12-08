#data types, strings, integers, booleans, floats

print("about"[2])
print("about"[-2])
# negative indexes start from the end of the string/array and work backwards. 
# -2 means the second number from the end 
# unlike the actual index where the counting starts from 0

# any thing inside quotes is treated like a string. 
# for large integers you can use underscores to take the place of commas
# to make it easier for human reading
# I.E. 23_399_286 would equal 23,399,286, 

print(23_399_286)

# type() gives the data type of the variable

print(type("hello"))
print(type(12345))
print(type(123.45))
print(type(True))

#the below code wont work, the + works with strings and cant/wont concatinate a sring with an int
# print("pie " + 12345)

number = len(input("enter your name"))
text = str(number)

print("number of letters in your name: " + text)

# math operations

print("may month " + str(5))
print(123+456)#addition
print(7-6)#subtraction
print(7-8)#subtracting to negative numbers
print(9*10)
print(7/3)#division - will cast the integers into a float
print(7//3)#division - leaves off the remainder, so leaves an int
print(7**2)#exponential

#order of operations follows PEMDAS

print(3*3+3/3-3)

lard = 84 / 1.65 ** 2

print(lard)

print(int(lard))#converts to an int by chopping off the decimal

print(round(lard))#converts to an int by rounding up or down 

print(round(lard,6))#rounds the number to the decimal places of accuracy

score = 0
score += 1 #adds the number to the variable and saves it as the variable
score -= 1 #subtracts the number to the variable and saves it as the variable
score *= 1 #multiplies the variable and saves it as the variable
score /= 1 #divides the variable and saves it as the variable
print(score)

#F strings

score = 0
height = 1.8
is_winning = True

print(f"Your score is = {score}, your height is {height}. Is it {is_winning} you can go fuck your self?")

#tip calculator

print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip_percentage = float(input("How much tip would you like to give? 10, 12, or 15? "))
people_on_bill = float(input("How many people to split the bill? "))
split_bill = round((total_bill + (total_bill * (tip_percentage / 100)))/people_on_bill, 2)
print(f"Each person should pay: ${split_bill}")