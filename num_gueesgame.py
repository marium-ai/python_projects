import random
print("welcome to number guesssing game")
number=random.randint(1,20)
attempts=0
while True:
    guess=int(input("guess any number: "))
    attempts +=1 
    if guess <number:
        print("too low think about a high numner")
    elif guess>number:
        print("too high think about low number")
    else:
        print("congraxxx🎉 you win the game in",attempts,"attempts")           
