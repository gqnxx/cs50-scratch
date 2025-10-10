from cs50 import get_float

def main():
    dollars = get_float("Change owed: ")
    while dollars < 0:
        dollars = get_float("Change owed: ")
    
    # Convert to cents to avoid floating point issues
    cents = round(dollars * 100)
    
    coins = 0
    
    # Count quarters (25 cents)
    coins += cents // 25
    cents %= 25
    
    # Count dimes (10 cents)
    coins += cents // 10
    cents %= 10
    
    # Count nickels (5 cents)
    coins += cents // 5
    cents %= 5
    
    # Count pennies (1 cent)
    coins += cents
    
    print(coins)

if __name__ == "__main__":
    main()