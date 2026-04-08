import random


ll  = int(input("Enter the lower limit : "))
ul = int(input("enter the upper limit : "))


random_number = random.randint(ll, ul)

chances = 1
while(chances<=5):
    guess = int(input("Guess the number : "))
    if(random_number == guess):
        print("You are winner")
    elif(guess > random_number):
        print("you have entered  higher number")
        chances = chances + 1
    elif(guess < random_number):
        print("You have entered lower number")
        chances = chances + 1

if(chances == 6):
    print("you have lost the game")
    print("Actual number is : ",random_number)