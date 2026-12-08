import math

num1, num2 = map(int, input().split())
target = min(num1, num2)
print(math.factorial(target))