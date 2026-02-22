def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                start = ord('A')
            else:
                start = ord('a')

            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


# Taking input from user
message = input("Enter your message: ")
shift_value = int(input("Enter shift value: "))

encrypted = encrypt(message, shift_value)
decrypted = decrypt(encrypted, shift_value)

print("\nEncrypted Message:", encrypted)
print("Decrypted Message:", decrypted)
