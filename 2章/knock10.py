with open("popular-names.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(len(lines))

# Unix command:
# wc -l popular-names.txt
