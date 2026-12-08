test_cases = int(input())
for _ in range(test_cases):
    left, right = map(int, input().split())
    if (left * 2) > right:
        print(-1, -1)
    else:
        print(left, left * 2)