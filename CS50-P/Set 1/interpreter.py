def main():
    num1, operation, num2 = input("Expression: ").split()
    num1 = float(num1)
    num2 = float(num2)
    match operation:
        case "+":
            print(num1 + num2)
        case "-":
            print(num1 - num2)
        case "*":
            print(num1 * num2)
        case "/":
            print(num1 / num2)
    
if __name__ == "__main__":
    main()