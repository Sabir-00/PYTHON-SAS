number = int(input("Enter your number: "))

count = 0
result = number
check = result
while True:
    if number <= 0:
        print("You must Enter a number greater than 0 !")
        break
    if result == 1:
        print(f'{count} steps, maximum {check}')
        break
    elif result % 2 == 0:
        result = result // 2
        count += 1
    elif result % 2 == 1:
        result = (result * 3) + 1
        count += 1
    if result > check:
        check = result
