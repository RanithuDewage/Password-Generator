import random
import string
import math


def get_yes_no(prompt_text):
    # Simple helper to validate yes/no inputs from the user
    while True:
        ans = input(prompt_text + " (y/n): ").strip().lower()
        if ans in ['y', 'yes']:
            return True
        elif ans in ['n', 'no']:
            return False
        else:
            print("  [!] Invalid input. Please enter 'y' or 'n'.")


def get_positive_int(prompt_text, min_val=1, max_val=128):
    # Make sure the user enters a valid number within range
    while True:
        user_in = input(prompt_text).strip()
        if not user_in.isdigit():
            print("  [!] Please enter a valid number.")
            continue
        
        val = int(user_in)
        if val < min_val:
            print(f"  [!] Minimum value allowed is {min_val}.")
        elif val > max_val:
            print(f"  [!] Maximum value allowed is {max_val}.")
        else:
            return val


def calculate_entropy(length, pool_size):
    # Formula: E = L * log2(R)
    # Using information entropy to check how strong the password actually is
    if pool_size == 0 or length == 0:
        return 0.0
    return round(length * math.log2(pool_size), 2)


def get_strength_label(entropy_bits):
    # Categorize password strength based on entropy bits
    if entropy_bits < 35:
        return "Weak (Easy to crack)"
    elif entropy_bits < 60:
        return "Moderate (Okay for basic accounts)"
    elif entropy_bits < 80:
        return "Strong (Good for important accounts)"
    else:
        return "Very Strong (Highly secure)"


def build_character_pool(use_upper, use_lower, use_digits, use_symbols):
    pool = ""
    mandatory_chars = []

    # Add selected sets and pick 1 random char from each to guarantee inclusion
    if use_upper:
        pool += string.ascii_uppercase
        mandatory_chars.append(random.choice(string.ascii_uppercase))
    if use_lower:
        pool += string.ascii_lowercase
        mandatory_chars.append(random.choice(string.ascii_lowercase))
    if use_digits:
        pool += string.digits
        mandatory_chars.append(random.choice(string.digits))
    if use_symbols:
        # Using standard safe punctuation marks
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        pool += symbols
        mandatory_chars.append(random.choice(symbols))

    return pool, mandatory_chars


def generate_single_password(length, use_upper, use_lower, use_digits, use_symbols):
    pool, password_chars = build_character_pool(use_upper, use_lower, use_digits, use_symbols)
    
    # Fill the rest of the password length with random choices from the combined pool
    remaining_len = length - len(password_chars)
    for _ in range(remaining_len):
        password_chars.append(random.choice(pool))
    
    # Shuffle the list so the mandatory characters aren't always at the front
    random.shuffle(password_chars)
    
    final_password = "".join(password_chars)
    entropy = calculate_entropy(length, len(pool))
    
    return final_password, entropy


def save_to_file(passwords_list):
    # Optional feature to save generated passwords locally
    filename = "saved_passwords.txt"
    try:
        with open(filename, "a") as f:
            f.write("--- Generated Passwords ---\n")
            for idx, (pwd, ent, label) in enumerate(passwords_list, 1):
                f.write(f"{idx}. {pwd}  [Entropy: {ent} bits | {label}]\n")
            f.write("\n")
        print(f"  [+] Successfully saved to '{filename}'!")
    except Exception as e:
        print(f"  [!] Could not save file: {e}")


def main():
    print("=" * 55)
    print("         CUSTOM PASSWORD GENERATOR & ANALYZER        ")
    print("=" * 55)

    while True:
        print("\n--- Step 1: Password Configuration ---")
        
        # Ask user which character types they want to include
        use_upper = get_yes_no("Include Uppercase letters (A-Z)?")
        use_lower = get_yes_no("Include Lowercase letters (a-z)?")
        use_digits = get_yes_no("Include Numbers (0-9)?")
        use_symbols = get_yes_no("Include Symbols (!@#$...)?")

        # Count how many types were selected
        selected_types_count = sum([use_upper, use_lower, use_digits, use_symbols])

        if selected_types_count == 0:
            print("\n  [!] You must select at least one character type! Let's try again.")
            continue

        # Minimum length should at least match the number of selected character types
        min_required_len = max(4, selected_types_count)
        length = get_positive_int(
            f"\nEnter password length (min {min_required_len}, recommended 12+): ",
            min_val=min_required_len,
            max_val=100
        )

        # Step 5: Allow generating multiple passwords at once
        count = get_positive_int(
            "How many passwords do you want to generate? (1-50): ",
            min_val=1,
            max_val=50
        )

        print("\n" + "-" * 55)
        print(f"Generating {count} password(s) of length {length}...")
        print("-" * 55)

        generated_batch = []

        for i in range(1, count + 1):
            pwd, entropy = generate_single_password(
                length, use_upper, use_lower, use_digits, use_symbols
            )
            strength = get_strength_label(entropy)
            generated_batch.append((pwd, entropy, strength))
            
            print(f"  {i:2d}. {pwd}")
            print(f"      -> Strength: {strength} (Entropy: {entropy} bits)")

        print("-" * 55)

        # Ask if user wants to save these to a text file
        if get_yes_no("\nDo you want to save these passwords to a text file?"):
            save_to_file(generated_batch)

        # Loop control to generate another batch or exit
        if not get_yes_no("\nWould you like to generate another set of passwords?"):
            print("\nThank you for using the Password Generator. Stay safe online!")
            break


if __name__ == "__main__":
    main()
