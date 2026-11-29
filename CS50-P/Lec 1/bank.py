def main():
    text = input("Greeting: ").strip()
    print(money(text))
    
def money(text):
    text = text.lower()
    if text.startswith("hello"):
        return "$0"
    elif text.startswith('h'):
        return "$20"
    else:
        return "$100"
        
main()