# Multiples of 3 or 5

n = int(input("Enter the range for finding the multiple of 3 or 5 : "))
total = 0
for i in range(n):
    if (i%3==0 or i%5==0):
        total += i
print(f"Sum of all multples present in range {n} =",total)
