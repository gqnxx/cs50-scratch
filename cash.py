def main():
    while True:
        try:
            dollars = float(input("Change owed: "))
            if dollars >= 0:
                break
        except ValueError:
            pass
    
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