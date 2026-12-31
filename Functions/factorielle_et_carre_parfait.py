def factorielle(n):
    if n < 2:
        return 1
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

def est_carre_parfait(number):
    if number == 0:
        return True
    for i in range(number + 1):
        if i * i == number:
            return True
    return False

n = int(input("Enter a number(factorial): "))
x = factorielle(n)
print(x)
y = int(input("what number to check: "))
a = est_carre_parfait(y)
print(a)

