def fibonacci_sum(n):
    a, b = 1, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total

n = int(input("Введите N: "))
print(fibonacci_sum(n))
