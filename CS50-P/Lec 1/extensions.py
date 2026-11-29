def main():    
    text = input("File name: ").strip().lower()
    position = text.rfind('.')
    suffix = text[position:]
    match suffix:
        case ".jpeg" | ".gif" | ".png":
            print(f"image/{suffix[1:]}")
        case ".pdf" | ".zip":
            print(f"application/{suffix[1:]}")
        case ".txt":
            print(f"text/plain")
        case ".jpg":
            print(f"image/jpeg")
        case _:
            print(f"application/octet-stream")
            
if __name__ == "__main__":
    main()