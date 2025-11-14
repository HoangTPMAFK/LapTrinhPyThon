import string

def decrypt(ciphertext):
    plaintext = ""
    for char in ciphertext:
        if char in string.ascii_uppercase:
            plaintext += chr((ord(char) - ord('A') - 3) % 26 + ord('A'))
        elif char in string.ascii_lowercase:
            plaintext += chr((ord(char) - ord('a') - 3) % 26 + ord('a'))
        else:
            plaintext += char
    return plaintext

ciphertext = input("Nhập văn bản cần giải mã: ")
decrypted_text = decrypt(ciphertext)
print("Văn bản đã giải mã:", decrypted_text)