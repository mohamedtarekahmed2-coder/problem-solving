test_cases = int(input())
for _ in range(test_cases):
    number, divider = map(int, input().split())
    answer = 0
    while number:
        if number < divider:
            answer += number
            number = 0
        elif (number % divider) == 0:
            number //= divider
            answer += 1
        else:
            answer += (number % divider) 
            number -= (number % divider)
    print(int(answer))