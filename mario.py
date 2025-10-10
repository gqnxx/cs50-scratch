from cs50 import get_int

def main():
    height = get_int("Height: ")
    while height < 1 or height > 8:
        height = get_int("Height: ")
    
    for i in range(1, height + 1):
        spaces = height - i
        hashes = i
        
        print(" " * spaces + "#" * hashes)

if __name__ == "__main__":
    main()