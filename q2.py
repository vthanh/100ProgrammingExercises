'''
Write a program which can compute the factorial of a given numbers. The results should be printed in a comma-separated sequence on a single line. Suppose the following input is supplied to the program: 8 Then, the output should be:40320
'''
from functools import reduce

n = int(input())

# Solution 1
i = 1
fact = 1
while i <= n:
    fact = fact * i
    i += 1
print(fact)

# Solution 2
def fact(x):
    if x == 0:
        return 1
    return x * fact(x - 1)

print(fact(n))

# Solution 3
def accumulator(acc, item):
    return acc * item

print(reduce(accumulator, range(1, n + 1)))

# Solution 4
print(reduce(lambda acc, x: acc * x, range(1, n + 1), 1))



