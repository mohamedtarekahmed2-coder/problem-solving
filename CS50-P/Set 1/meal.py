def main():
    time = input("What time is it? ").strip()
    timeFloat = convert(time)
    if 7 <= timeFloat <= 8:
        print("breakfast time")
    elif 12 <= timeFloat <= 13:
        print("lunch time")
    elif 18 <= timeFloat <= 19:
        print("dinner time")
    
def convert(time):
    pos = time.find(':')
    hours = float(time[:pos])
    minutes = float(time[pos + 1:])
    return hours + (minutes / 60)
    
if __name__ == "__main__":
    main()