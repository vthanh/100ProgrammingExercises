'''
Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, between 2000 and 3200 (both included).The numbers obtained should be printed in a comma-separated sequence on a single line.
'''
# Solution 1 with range
def q1_range(start, end):
    return [i for i in range(start, end + 1) if i % 7 == 0 and i % 5 != 0]

print(', '.join(map(str, q1_range(2000, 3201)))) # can use lambda x: str(x) instand of str 

print(*q1_range(2000, 3201), sep=', ')

# Solution 2 with 
print(*(i for i in range(2000, 3201) if i%7 == 0 and i%5 != 0), sep=", ")
