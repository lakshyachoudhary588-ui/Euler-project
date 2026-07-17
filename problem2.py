# Even Fibonacci Numbers
a = 1
b = 2
sum = 0
while b <= 4000000:
    if b % 2 == 0:
        sum = sum + b
    a, b = b, a + b
print("the sum of even numbers in fibonaci series till 4 million is :",sum)