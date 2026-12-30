height = int(input("Enter the height: "))

if height < 0:
    print("You need to put a positive number !")
i = 0
count = 0
space = height
stars = 1
while i < height:
    count = 0
    space = space - 1
    while count < space:
        print(" ", end = "")
        count += 1
    if i == 0:
        print("*\n", end = "")
    elif i > 0:
        stars += 2
        count = 0
        while count < stars:
            if count + 1 == stars:
                print("*\n", end = "")
            else:
                print("*", end = "")
            count += 1
    i += 1
