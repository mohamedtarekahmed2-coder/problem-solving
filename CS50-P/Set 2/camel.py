def from_camel_to_snake():
    text = input("camelCase: ").strip()
    answer = ""
    for ch in text:
        if ch.isupper():
            answer += '_' + ch.lower()
        else:
            answer += ch
    return answer

def main():
    print(f"snake_case: {from_camel_to_snake()}")
        
if __name__ == "__main__":
    main()