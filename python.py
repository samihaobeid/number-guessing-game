import random
number = random.randint(1,100)
print("Guess the number between 1 and 100:")
attempt=0

a = int(input("Enter guess:"))
while a !=number:
    if a<number:
        print("Too low")
        attempt+=1
        a = int(input("Enter guess:"))
    elif a>number :
        print("Too high")
        attempt+=1
        a = int(input("Enter guess:"))
    else :
        print(f"Correct! You guessed it in {attempt} attempts")


