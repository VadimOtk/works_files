def caesar_encrypt(text, shift=3):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('А') if char.isupper() and 'А' <= char <= 'Я' else ord('а')
            if not ('А' <= char <= 'Я' or 'а' <= char <= 'я'):
                base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 32 + base)
        else:
            result += char
    return result

with open('resource/secret.txt', 'r', encoding='utf-8') as f:
    text = f.read()

encrypted = caesar_encrypt(text)

with open('resource/encrypted.txt', 'w', encoding='utf-8') as f:
    f.write(encrypted)

decrypted = caesar_encrypt(encrypted, -3)

with open('resource/decrypted.txt', 'w', encoding='utf-8') as f:
    f.write(decrypted)