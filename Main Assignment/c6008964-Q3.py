from random import *
x = randint(1,100)
y = int(input("Pick a number from 1 to 100:"))
count=5
def Guesses(count):
    if count ==0:
        print("You lost. The number was",x)
    else:
        print("You have", count, "guesses left")
while y !=x and count > 0:
    if y>x:
        print("Too high")
        y= int(input("Try again:"))
    Guesses(count-1)
    elif y<x:
           print("Too low")
           y= int(input("Try again:"))
           Guesses(count-1)
    else:
        break
print("You got it :)")
