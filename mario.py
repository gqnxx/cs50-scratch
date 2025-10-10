def main():
    while True:
        try:
            height = int(input("Height: "))
            if height >= 1 and height <= 8:
                break
        except ValueError:
            pass
    
    for i in range(1, height + 1):
        spaces = height - i
        hashes = i
        
        print(" " * spaces + "#" * hashes)

if __name__ == "__main__":
    main()