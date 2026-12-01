def n_gram(sequence, n):
    return {sequence[i:i+n] for i in range(len(sequence) - n + 1)}


X = n_gram("paraparaparadise", 2)
Y = n_gram("paragraph", 2)

print("和集合:", X | Y)
print("積集合:", X & Y)
print("差集合:", X - Y)

print("'se' in X:", "se" in X)
print("'se' in Y:", "se" in Y)

# Unix command:
# python -c "a='paraparaparadise'; b='paragraph'; x={a[i:i+2] for i in range(len(a)-1)}; y={b[i:i+2] for i in range(len(b)-1)}; print(x|y); print(x&y); print(x-y); print('se' in x); print('se' in y)"
