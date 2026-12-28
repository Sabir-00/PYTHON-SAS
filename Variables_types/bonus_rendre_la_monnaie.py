Number = int(input("enter a number: "))

print(f'\nMonnaie à rendre : {Number}')
# while Number != 0:
    # a = Number / 50
    # Number %= 50
    # print(f'Billets de 50 : {int(a)}')
    # a = Number / 20
    # Number %= 20
    # print(f'Billets de 20 : {int(a)}')
    # a = Number / 10
    # Number %= 10
    # print(f'Billets de 10 : {int(a)}')
    # a = Number / 5
    # Number %= 5
    # print(f'Billets de 5 : {int(a)}')
    # a = Number / 2
    # Number %= 2
    # print(f'Billets de 2 : {int(a)}')
    # a = Number / 1
    # Number %= 1
    # print(f'Billets de 1 : {int(a)}')

array = [50, 20, 10, 5, 2, 1]
for i in range(len(array)):
    a = Number / array[i]
    Number %= array[i]
    print(f'Billets de {array[i]} : {int(a)}')