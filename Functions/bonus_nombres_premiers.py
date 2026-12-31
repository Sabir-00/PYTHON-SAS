def est_premier(n):
    for i in range(1, n + 1):
        if n < 2:
            return False
        if i == n or i == 1:
            continue
        if n % i == 0:
            return False
    return True

def compter_premier(limite):
    count = 0
    for i in range(1, limite + 1):
        a = est_premier(i)
        if a == True:
            count += 1
    return count

a = est_premier(97)
print(a)

b = compter_premier(100)
print(b)