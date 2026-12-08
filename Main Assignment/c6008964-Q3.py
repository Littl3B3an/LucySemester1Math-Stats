from random import *
x = randint(1,100) #This makes it so it picks a random number.
y = int(input("Pick a number from 1 to 100:"))
count=5
def Guesses(count):
    if count ==0:
        print("You lost. The number was",x)
    else:
        print("You have", count, "guesses left")
        
while y !=x and count > 0: #This is it doesn't continue on forever even if you are out of chances to guess.
    if y>x:
        print("Too high")
        
    elif y<x:
           print("Too low")
    count=count-1
    Guesses(count)
    if count > 0:
        y=int(input("Try again:"))

if y==x:
    print("You got it :)")
