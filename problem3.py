# Largest Prime Factor
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True
largest = 1
n = int(input("enter the number to check max prime factor:"))
for i in range(2, n + 1):
    if n % i == 0 and is_prime(i):
        largest = i

print(largest)