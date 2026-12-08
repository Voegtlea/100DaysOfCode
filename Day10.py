# def format_name(name):
#     out_name = name.title()

#     return out_name


# def combine_name(first, last):
#     """ so apparently these are doc strings not block comment out stuff"""
#     name = first + " " + last
    
#     return name

# first_name = 'john'
# last_name = 'west'


# print(format_name(combine_name(first_name,last_name)))

""" so apparently these are doc strings not block comment out stuff"""
# and also apparently i can comment out blocks of stuff by highlighting all the stuff and hitting ctrl + /

# alright lets
# try that on 
# multiple lines

# Well
# StopAsyncIteration
# That 
# Dandy

#apparently something else i can do is set a varible equal to a function name

def potato_salad(input1, input2):
    print(input1, input2)

cornchips = potato_salad

cornchips('potato', 'salad')

#this apparently can be used with a dictionary

def poato(once,twice):
    print(once,twice)

def potato(once,twice):
    print(once,twice)

def potao(once,twice):
    print(once,twice)

somefunstuff = {
    'k': poato,
    'j': potato,
    'l': potao
}

somefunstuff['k']('potato','salad')

# i dont see the point of ever needing this but knowing the syntax will be good for debugging other peoples code

def add(n1, n2):
    return n1+n2

def subtract(n1 , n2):
    return n1 - n2

def multiply(n1 , n2):
    return n1 * n2

def divide(n1 , n2):
    return n1 / n2

def clearSolution(solution):
    solution = 0

def text_inputs(num1, num2, flag):
    if flag == False:
        num1 = int(input('enter a number: '))
    num2 = int(input('enter a second number: '))
    symbol = input('enter a mathmatical function type + , - , * , or /')
    return solve_equation(num1,num2,symbol)

def solve_equation(num1,num2,symbol):
    if symbol == '+':
        solution = add(num1,num2)
    elif symbol == '-':
        solution = subtract(num1,num2)
    elif symbol == '*':
        solution = multiply(num1, num2)
    elif symbol == '/':
        solution = divide(num1,num2)
    print(f'{num1} {symbol} {num2} "=" {solution}')
    return solution

solution = 0
flag = False
end = False

saved_number = text_inputs(0,0,flag)

#start looping
while end == False:
    next_step = input(f'Type "c" to continue with {saved_number}, type "v" to start a new calculation, type "x" to end')

    if next_step == 'c':
        text_inputs(saved_number,0,True)
    elif next_step == 'v':
        text_inputs(0,0,False)
    elif next_step == 'x':
        end = True
    else:
        print("That was not a valid choice")





