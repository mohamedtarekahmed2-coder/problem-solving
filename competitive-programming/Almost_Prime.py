def main():
    number = int(input())
    prime_divisors_count = [0] * (number + 1)
    for i in range(2, len(prime_divisors_count)):
        if prime_divisors_count[i] == 0:
            j = 2
            while i * j < len(prime_divisors_count):
                prime_divisors_count[i * j] += 1
                j+=1

    answer = prime_divisors_count.count(2)
    print(answer)


if __name__ == "__main__":
    main()
