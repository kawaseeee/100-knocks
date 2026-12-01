with open("popular-names.txt", "r", encoding="utf-8") as f:
    for i in range(10):
        line = f.readline()
        if not line:
            break
        name = line.strip().split("\t")[0]
        print(name)

# Unix command:
# cut -f 1 popular-names.txt | head -n 10
