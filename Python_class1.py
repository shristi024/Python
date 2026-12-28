## Learning from - freeCodeCamp.org (youtube)
print("Hello world")
name= "Shristi"                                       #Stored string
age = "19"                              
num = 9000.22                                         #Stored number
is_female=True                                        #Stored boolean value
print("My name is "+name+"!")
print("I am "+age+" years old")


### ----- STRINGS ----- ###
print("Hii!!\nByeee")                                 #new line
print("\"I wanted to print the double quotes\"")      #Escape character
a="KEEP SMILING"
print(a+" ALWAYS")                                    #concatenation of two strings
#String functions
print(a.lower())
print(a.isupper())
print(a.lower().isupper())
print(len(a))
print(a[0])                                           #print a ltter using index
print(a.index("E"))                                   #print index of a letter
print(a.replace("SMILING","CRYING"))

### ----- NUMBERS ----- ###
print(3.76 + 4.90)
print(10 % 3)
print(str(225)+ " is divisible by 5")                 #Convert to a string
#Mathematical operations
num= -333.232
print(abs(num))                                       #absolute value
print(pow(5,2))                                       #power(exponent)
print(max(67,89))                                     #maximum num b/w the two nums
print(round(8.99999)) 
from math import *                                    #import math module
print(floor(3.2))                                     #gives int part(removes decimal part)(rounds off to lowest)
print(ceil(3.2))                                      #gives greatest round off num
print(sqrt(144))

### ----- INPUT FROM USER ---- ###
lil_name=input("HEY!! WHAT'S YOUR NAME LIL GURLLLLL?\n")
print("Ohh hiiii "+lil_name+"\nHow old are you?")
lil_age=input()
print("ohkay..you look too young to be "+lil_age)