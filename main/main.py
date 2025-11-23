import random
import string
import sys

def generate_secure_password():
    """
    Generates a randomized password based on user input for length and character sets.
    """
    print("--- Secure Password Generator ---")
    
    while True:
        try:
            length = int(input("Enter desired password length (4-32): "))
            if 4 <= length <= 32:
                break
            else:
                print("Length must be between 4 and 32.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    print("\nSelect character sets to include (y/n):")
    
    include_upper = input("Include Uppercase letters (A-Z)? (y/n): ").lower().startswith('y')
    include_lower = input("Include Lowercase letters (a-z)? (y/n): ").lower().startswith('y')
    include_numbers = input("Include Numbers (0-9)? (y/n): ").lower().startswith('y')
    include_symbols = input("Include Symbols (!@#$...) (y/n): ").lower().startswith('y')

    char_sets = {
        'uppercase': string.ascii_uppercase,
        'lowercase': string.ascii_lowercase,
        'numbers': string.digits,
        'symbols': "!@#$%^&*()_+[]{}|;:,.<>?/~`"
    }
    
    available_chars = ""
    required_chars = []
    
    if include_upper:
        available_chars += char_sets['uppercase']
        required_chars.append(random.choice(char_sets['uppercase']))
    
    if include_lower:
        available_chars += char_sets['lowercase']
        required_chars.append(random.choice(char_sets['lowercase']))
        
    if include_numbers:
        available_chars += char_sets['numbers']
        required_chars.append(random.choice(char_sets['numbers']))
        
    if include_symbols:
        available_chars += char_sets['symbols']
        required_chars.append(random.choice(char_sets['symbols']))


    if not available_chars:
        print("\nError: You must select at least one character set. Aborting.")
        return


    password_list = required_chars
    
    remaining_length = length - len(required_chars)
    for _ in range(remaining_length):
        password_list.append(random.choice(available_chars))
    

    random.shuffle(password_list)
    
    final_password = "".join(password_list)

    print("\n---------------------------------")
    print(f"Generated Password (Length {length}):")
    print(f"-> {final_password}")
    print("---------------------------------")

if __name__ == "__main__":
    generate_secure_password()