mod = 10**9 + 7


def exp(a, b):
    if b == 0:
        return 1
    if b == 1:
        return a
    num = exp(a, b // 2)
    num *= num
    num %= mod
    if b % 2:
        return (num * a) % mod
    else:
        return num


def main():
    number1, number2 = map(int, input().split())
    print(exp(number1, number2))


if __name__ == "__main__":
    test_cases = int(input())
    for _ in range(test_cases):
        main()
