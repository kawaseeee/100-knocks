text = "Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can."

words = text.replace(".", "").split()

one_char_positions = {1, 5, 6, 7, 8, 9, 15, 16, 19}

result = {}

for i, word in enumerate(words, start=1):
    if i in one_char_positions:
        result[i] = word[0]
    else:
        result[i] = word[:2]

print(result)

# Unix command:
# python -c "s='Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can.'; p={1,5,6,7,8,9,15,16,19}; print({i:(w[0] if i in p else w[:2]) for i,w in enumerate(s.replace('.', '').split(),1)})"
