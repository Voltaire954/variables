# Simple prints
print("Hissssssssss........")  # Prints text to the terminal

# Variables and arithmetic
THIS = 2 + 3  # THIS holds the result of 2 + 3
print(THIS)   # Prints the value of THIS

# Strings
course = "python \nprogrammer"  # course holds a string with a newline character (\n)
print(course[:], "!!!!!!!!!!!!!!!!!!!!")  # Prints the full string and adds exclamation marks

# Combining strings
first = "chris"
last = "volt"
full = f"{first} {last}"  # f-string combines first and last variables
print(full)

# String methods
print(first.upper())       # Convert all letters in 'first' to uppercase
print(full.title())        # Capitalize the first letter of every word in 'full'
print(full.capitalize())   # Capitalize the first letter of 'full'
print(full.strip())        # Remove any leading/trailing whitespace
print(full.find("vo"))     # Returns the starting index of substring "vo" in 'full'
print(full.replace("c","K"))  # Replace all occurrences of "c" with "K"
print("ch" in full)        # Returns True if substring "ch" is in 'full', else False

# Numbers and arithmetic
print(10 + 3)   # Addition
print(10 - 3)   # Subtraction
print(10 * 3)   # Multiplication
print(10 / 3)   # Division (returns float)
print(10 // 3)  # Floor division (returns integer part)
print(10 % 3)   # Modulus (remainder)
print(10 ** 3)  # Exponentiation (10 to the power of 3)

# Built-in functions
print(round(2.8))    # Round to nearest integer
print(abs(-2.8))     # Absolute value

# Type conversions
# int(x) converts x to integer
# float(x) converts x to float
# bool(x) converts x to boolean
# str(x) converts x to string

# User input
x = input("x: ")          # Get input from user as a string
y = int(x) + 1            # Convert x to integer, add 1, and store in y
print(f"x: {x}, y: {y}")  # f-string prints values of x and y

# Conditional statements
temperature = 32
"""
If statement checks the temperature variable and prints messages based on the value
"""
if temperature > 30:
    print("It's warm")
    print("Drink water")
elif temperature < 20:
    print("It's nice")
else:
    print("It's okay")
print("DONE")

# Ternary operator
message = "It's warm" if temperature >= 30 else "It's nice out"
print(message)

# Comparison operations examples
# 1 > 10    # False
# 1 < 10    # True
# 1 == 1    # True
# 1 != 10   # True

# For loops
for number in range(3):
    print("Attempt", number + 4, (number + 4) * "dominican")
    # Loops 3 times, prints attempt number and repeats "dominican" that many times

# Break in loop example
successful = True
for number in range(5):
    print("Attempt")
    if successful:
        print("GOOD JOB")
        break  # Stops the loop as soon as successful is True

# print("Hissssssssss........")#PRINTS VALUE TO TERMINAL
# THIS = 2 + 3 #THIS IS A VARIABLE THAT HOLDS THE 2 + 3 EQUATION
# print(THIS)# PRINTS THE VALUE OF THIS VARIABLE TO TERMINAL

# course = "python \nprogrammer"#COURSE HOLDS THE VALUE STRING PYTHON AND NEW LINE, STRING PROGRAMMER.

# print(course[:],"!!!!!!!!!!!!!!!!!!!!")#PRINTS THE INFORMATION IDK :



# first = "chris"
# last= "volt"
# # full = first +" " + last
# full = f"{first} {last}"
# print (full)# FULL IS A F STRING THAT COMBINES FIRST VARIABLE AND LAST VARIABLE

# print(first.upper()) #capitalize whole string
# print(full.title()) #capitalize the begining of every word
# print(full.capitalize()) #capitalize whole string
# print(full.strip()) #takes off any spaces
# print(full.find("vo"))#gives index of
# print(full.replace("c","K")) #replace the c with k
# print("ch" in full) #boolean checks


# print(10 + 3) #addition
# print(10 - 3) #subtract
# print(10 * 3) #multiply
# print(10 / 3) #divide  gives integer
# print(10 // 3) #divide for number
# print(10 % 3) # remainder
# print(10 ** 3) #exponenents


# print(round(2.8))
# print(abs(-2.8))

# #Conversions
# # int(x) converts to a integer
# # float(x) converts to a number
# # bool(x) converts to boolean
# # str(x) converts into a string



# x= input("x: ")#INPUT IS A METHOD THAT TAKES IN THE INPUT FROM USER AS A STRING

# y = int(x) + 1 #INT CHANGES X FROM A STRING TO INTEGER THEN ADDS THE INTEGERS AND STORES THEM AS Y

# print (f"x: {x}, y: {y}")#F STRING THAT CALLS THE VARIABLES X AND Y


# temperature = 32
# """
# A IF STATEMENT CHECKS THE TEMPERATURE VARIABLE ADN RETURNS THE RESULT OF THE DAY
# """
# if temperature > 30:
#     print("its warm")
#     print("drink water")
# elif temperature < 20:
#     print("its nice")
# else:
#     print("its okay")
# print("DONE")

# #Terniary
# message = "its warm" if temperature >= 30 else "its nice out"
# print(message)
# #comparison opertations
# # 1 > 10
# # 1 < 10
# # 1 == 1
# # 1 != 10

# for number in range(3):
#     print("attempt" ,number+4, (number+4)*"dominican")


# successful = True
# for number in range(5):
#     print("Attempt")
#     if successful:
#         print("GOODJOB")
#         break
