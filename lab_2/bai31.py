import string

def encrypt(plaintext):
    ciphertext = ""
    for char in plaintext:
        if char in string.ascii_uppercase:
            ciphertext += chr((ord(char) - ord('A') + 3) % 26 + ord('A'))
        elif char in string.ascii_lowercase:
            ciphertext += chr((ord(char) - ord('a') + 3) % 26 + ord('a'))
        else:
            ciphertext += char
    return ciphertext

plaintext = input("Nhập văn bản cần mã hóa: ")
encrypted_text = encrypt(plaintext)
print("Văn bản đã mã hóa:", encrypted_text)