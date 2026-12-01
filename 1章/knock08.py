def cipher(text):
    result = ""

    for char in text:
        if char.islower():
            result += chr(219 - ord(char))
        else:
            result += char

    return result


message = "I am an NLPer"

encrypted = cipher(message)
decrypted = cipher(encrypted)

print("暗号化:", encrypted)
print("復号化:", decrypted)

# Unix command:
# python -c "f=lambda s: ''.join(chr(219-ord(c)) if c.islower() else c for c in s); s='I am an NLPer'; print(f(f(s))); print(f(s))"
