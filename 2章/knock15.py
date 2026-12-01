import os

with open("popular-names.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

n = 10
os.makedirs("outputs", exist_ok=True)

for i in range(n):
    start = len(lines) * i // n
    end = len(lines) * (i + 1) // n

    with open(f"outputs/chunk_{i}.txt", "w", encoding="utf-8") as f:
        f.writelines(lines[start:end])

# Unix command:
# split -n 10 -d popular-names.txt output/part
