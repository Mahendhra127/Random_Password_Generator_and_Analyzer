import random
import string
import math

# --- 1. Password Generation ---

def generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols):
    """Generates a password based on specified criteria."""
    character_pool = ""
    password = [] # Use a list to build the password for easier shuffling later

    # Build the character pool based on user choices
    if use_uppercase:
        character_pool += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase)) # Ensure at least one uppercase
    if use_lowercase:
        character_pool += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase)) # Ensure at least one lowercase
    if use_digits:
        character_pool += string.digits
        password.append(random.choice(string.digits)) # Ensure at least one digit
    if use_symbols:
        # Define a common set of symbols, you can customize this
        symbols_set = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        character_pool += symbols_set
        password.append(random.choice(symbols_set)) # Ensure at least one symbol

    # If no character types are selected, default to lowercase (or handle error)
    if not character_pool:
        print("Error: No character types selected. Defaulting to lowercase letters.")
        character_pool = string.ascii_lowercase
        # We don't force a character here since it's a fallback

    # Calculate how many more characters are needed
    remaining_length = length - len(password)

    # Fill the rest of the password with random characters from the combined pool
    # ensuring we don't exceed the desired length if initial choices already filled it up
    if remaining_length > 0:
        for _ in range(remaining_length):
            password.append(random.choice(character_pool))
    elif remaining_length < 0: # If length is too short for guaranteed characters
        print(f"Warning: Desired length {length} is too short to include one of each selected character type.")
        print(f"Password will be {len(password)} characters long and include one of each selected type.")
        # Password is already longer than 'length' because we added one of each type.
        # We will shuffle it as is. No need to truncate if guaranteeing types is priority.

    # Shuffle the resulting password list to ensure randomness of character positions
    random.shuffle(password)

    return "".join(password)

# --- End of Password Generation ---

# --- Main execution block (will be expanded later) ---
if __name__ == "__main__":
    print("--- Secure Password Generator & Analyzer ---")

    # Get user input for password generation
    try:
        length = int(input("Enter desired password length (e.g., 12): "))
        if length <= 0:
            print("Password length must be a positive number.")
            exit() # Simple exit for now

        use_uppercase = input("Include uppercase letters? (yes/no): ").strip().lower() == 'yes'
        use_lowercase = input("Include lowercase letters? (yes/no): ").strip().lower() == 'yes'
        use_digits = input("Include digits? (yes/no): ").strip().lower() == 'yes'
        use_symbols = input("Include symbols? (yes/no): ").strip().lower() == 'yes'

        if not (use_uppercase or use_lowercase or use_digits or use_symbols):
            print("Error: You must select at least one character type to include!")
        else:
            generated_pass = generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)
            print(f"\nGenerated Password: {generated_pass}")

    except ValueError:
        print("Invalid input. Please enter a number for length.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# ... (keep the existing code from above) ...

# --- 2. Password Strength Analysis ---

def calculate_entropy(password):
    """Calculates the entropy of a password."""
    if not password:
        return 0.0

    possible_characters = 0
    char_sets = {
        "lowercase": string.ascii_lowercase,
        "uppercase": string.ascii_uppercase,
        "digits": string.digits,
        "symbols": "!@#$%^&*()_+-=[]{}|;:,.<>?" # Same set as generator
    }

    # Determine the character pool size (R) based on characters present in the password
    present_char_types = set()
    for char in password:
        if char in char_sets["lowercase"]:
            present_char_types.add("lowercase")
        elif char in char_sets["uppercase"]:
            present_char_types.add("uppercase")
        elif char in char_sets["digits"]:
            present_char_types.add("digits")
        elif char in char_sets["symbols"]:
            present_char_types.add("symbols")
        # else: # Character not in our defined sets (e.g. unicode, less common symbols)
        #     possible_characters += 1 # Could add 1 for each unknown unique char, or have a larger 'other' pool
                                    # For simplicity, we'll stick to defined sets here.
                                    # If a char is not in any set, it won't contribute to R as defined.

    if "lowercase" in present_char_types:
        possible_characters += len(char_sets["lowercase"])
    if "uppercase" in present_char_types:
        possible_characters += len(char_sets["uppercase"])
    if "digits" in present_char_types:
        possible_characters += len(char_sets["digits"])
    if "symbols" in present_char_types:
        possible_characters += len(char_sets["symbols"])

    if possible_characters == 0: # Should not happen if password is not empty
        return 0.0

    # Entropy E = L * log2(R)
    length = len(password)
    entropy = length * math.log2(possible_characters)
    return entropy

def get_strength_feedback(entropy):
    """Provides qualitative feedback based on entropy value."""
    if entropy < 40:
        return f"Very Weak (Entropy: {entropy:.2f} bits)"
    elif entropy < 60:
        return f"Weak (Entropy: {entropy:.2f} bits)"
    elif entropy < 80:
        return f"Moderate (Entropy: {entropy:.2f} bits)"
    elif entropy < 100:
        return f"Strong (Entropy: {entropy:.2f} bits)"
    else:
        return f"Very Strong (Entropy: {entropy:.2f} bits)"

# --- End of Password Strength Analysis ---

# --- Main execution block (MODIFIED) ---
if __name__ == "__main__":
    print("--- Secure Password Generator & Analyzer ---")

    while True:
        choice = input("\nChoose an action:\n1. Generate Password\n2. Analyze Password Strength\n3. Exit\nEnter choice (1/2/3): ").strip()

        if choice == '1':
            try:
                length = int(input("Enter desired password length (e.g., 12): "))
                if length <= 0:
                    print("Password length must be a positive number.")
                    continue

                use_uppercase = input("Include uppercase letters? (yes/no): ").strip().lower() == 'yes'
                use_lowercase = input("Include lowercase letters? (yes/no): ").strip().lower() == 'yes'
                use_digits = input("Include digits? (yes/no): ").strip().lower() == 'yes'
                use_symbols = input("Include symbols? (yes/no): ").strip().lower() == 'yes'

                if not (use_uppercase or use_lowercase or use_digits or use_symbols):
                    print("Error: You must select at least one character type to include for generation!")
                else:
                    generated_pass = generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)
                    print(f"\nGenerated Password: {generated_pass}")
                    entropy_val = calculate_entropy(generated_pass)
                    strength = get_strength_feedback(entropy_val)
                    print(f"Password Strength: {strength}")

            except ValueError:
                print("Invalid input. Please enter a number for length.")
            except Exception as e:
                print(f"An unexpected error occurred during generation: {e}")

        elif choice == '2':
            password_to_analyze = input("Enter password to analyze: ")
            if not password_to_analyze:
                print("Password cannot be empty.")
            else:
                entropy_val = calculate_entropy(password_to_analyze)
                strength = get_strength_feedback(entropy_val)
                print(f"Password Strength: {strength}")

        elif choice == '3':
            print("Exiting tool. Stay safe!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")