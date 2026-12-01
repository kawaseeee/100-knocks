with open("popular-names.txt", "r", encoding="utf-8") as f:
    for i in range(10):
        line = f.readline()
        if not line:
            break
        print(line, end="")

# Unix command:
# head -n 10 popular-names.txt
