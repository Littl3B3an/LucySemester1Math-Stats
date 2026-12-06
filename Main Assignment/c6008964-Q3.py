from random import *
x = randint(0,100)
y = int(input("Pick a number from 1 to 100:"))
count=5
def Guesses(count):
    if count ==0:
        print("You lost. The number was")
    else:
        print("You have guesses left")
