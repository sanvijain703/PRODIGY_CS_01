def caesar_cipher(text, shift, mode):
    result = ""

    # Normalize shift to handle values > 26
    shift = shift % 26

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                new_char = chr((ord(char) - start + shift) % 26 + start)
            elif mode == "decrypt":
                new_char = chr((ord(char) - start - shift) % 26 + start)

            result += new_char
        else:
            # Keep non-alphabet characters unchanged
            result += char

    return result


# ===== Main Program =====
print("🔐 Caesar Cipher Program")
choice = input("Type 'encrypt' or 'decrypt': ").lower()
message = input("Enter your message: ")
shift_value = int(input("Enter shift value: "))

output = caesar_cipher(message, shift_value, choice)
print(f"\nResult: {output}")
