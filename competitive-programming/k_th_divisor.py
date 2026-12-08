number, position = map(int, input().split())
small = []
large = []
i = 1
while i * i <= number:
    if number % i == 0:
        small.append(i)
        if i != number // i:
            large.append(number // i)
        if position <= len(small):
            break
    i += 1

divisor = small + large[::-1]

if position <= len(divisor):
    print(divisor[position - 1])
else:
    print(-1)
