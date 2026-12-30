import random

def rand():
    i = 0
    x = random.randint(0, 1000)
    while True:
        number = int(input("Your number : "))
        if number == x:
            i += 1
            print(f'Bravo, found in {i} tries')
            break
        elif number > x :
            print("Too big")
            i += 1
        elif number < x:
            print("Too small")
            i += 1

def exer():
    i = 0
    while True:
        number = int(input("Your number : "))
        if number == 37:
            i += 1
            print(f'Bravo, found in {i} tries')
            break
        elif number > 37 :
            print("Too big")
            i += 1
        elif number < 37:
            print("Too small")
            i += 1

exer()