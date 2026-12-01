def coke_machine():
    price = 50
    while price > 0:
        print(f"Amount Due: {price}")
        coin = int(input("Insert Coin: "))
        match coin:
            case 25 | 10 | 5:
                price -= coin
    print(f"Change Owed: {abs(price)}")


def main():
    coke_machine()
        
if __name__ == "__main__":
    main()