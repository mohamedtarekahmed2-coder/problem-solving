def shorten():
    text = input("Input: ").strip()
    forbidden = {'a', 'e', 'o', 'i', 'u'}
    answer = ""
    
    for ch in text:
        if ch.lower() not in forbidden:
            answer += ch

    print(f"Output: {answer}")

def main():
    shorten()
        
if __name__ == "__main__":
    main()