str1 = "パトカー"
str2 = "タクシー"

result = ""

for a, b in zip(str1, str2):
    result += a + b

print(result)

# Unix command:
# python -c "print(''.join(a + b for a, b in zip('パトカー', 'タクシー')))"
