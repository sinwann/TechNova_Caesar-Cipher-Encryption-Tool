def caesar_cipher(text, shift, mode='encrypt'):
    """Encrypts or decrypts text using the Caesar cipher."""
    result = []
    
    # Reverse shift for decryption
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            # Handle uppercase and lowercase letters separately
            start = ord('A') if char.isupper() else ord('a')
            # Shift within the 26-letter alphabet range
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result.append(new_char)
        else:
            # Keep spaces, numbers, and symbols unchanged
            result.append(char)
            
    return "".join(result)


def vigenere_cipher(text, key, mode='encrypt'):
    """Bonus: Encrypts or decrypts text using the Vigenère cipher."""
    result = []
    key = key.lower()
    key_index = 0

    if not key.isalpha():
        print("Warning: Key should contain letters only. Non-alphabet characters ignored.")

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            # Determine shift based on current key character
            shift = ord(key[key_index % len(key)]) - ord('a')
            if mode == 'decrypt':
                shift = -shift

            new_char = chr((ord(char) - start + shift) % 26 + start)
            result.append(new_char)
            
            # Move to next letter in the key
            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def main():
    print("=" * 40)
    print("      ENCRYPTION / DECRYPTION TOOL      ")
    print("=" * 40)
    
    print("\nChoose Cipher:")
    print("1. Caesar Cipher")
    print("2. Vigenère Cipher (Bonus)")
    
    cipher_choice = input("\nEnter choice (1 or 2): ").strip()
    
    print("\nChoose Mode:")
    print("1. Encrypt")
    print("2. Decrypt")
    
    mode_choice = input("Enter choice (1 or 2): ").strip()
    mode = 'encrypt' if mode_choice == '1' else 'decrypt'
    
    text = input("\nEnter your message: ")

    if cipher_choice == '1':
        while True:
            try:
                shift = int(input("Enter shift key (integer): "))
                break
            except ValueError:
                print("Invalid input! Please enter a whole number.")
                
        output = caesar_cipher(text, shift, mode)
        cipher_name = "Caesar Cipher"
        key_display = f"Shift = {shift}"
        
    elif cipher_choice == '2':
        key = input("Enter keyword (e.g., SECRET): ").strip()
        output = vigenere_cipher(text, key, mode)
        cipher_name = "Vigenère Cipher"
        key_display = f"Keyword = {key}"
        
    else:
        print("Invalid cipher selection.")
        return

    # Display Results
    print("\n" + "-" * 40)
    print(f"Algorithm : {cipher_name}")
    print(f"Operation : {mode.upper()}")
    print(f"Key       : {key_display}")
    print(f"Original  : {text}")
    print(f"Result    : {output}")
    print("-" * 40)


if __name__ == "__main__":
    main()