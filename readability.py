from cs50 import get_string
import re

def main():
    text = get_string("Text: ")
    
    # Count letters (alphabetic characters)
    letters = len(re.findall(r'[a-zA-Z]', text))
    
    # Count words (split by spaces)
    words = len(text.split())
    
    # Count sentences (ending with . ! ?)
    sentences = len(re.findall(r'[.!?]', text))
    
    # Calculate Coleman-Liau index
    L = (letters / words) * 100
    S = (sentences / words) * 100
    
    index = 0.0588 * L - 0.296 * S - 15.8
    grade = round(index)
    
    if grade < 1:
        print("Before Grade 1")
    elif grade >= 16:
        print("Grade 16+")
    else:
        print(f"Grade {grade}")

if __name__ == "__main__":
    main()