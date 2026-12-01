with open("popular-names.txt", "r", encoding="utf-8") as f:
    names = set()

    for line in f:
        name = line.strip().split("\t")[0]
        names.add(name)

for name in sorted(names):
    print(name)

# Unix command:
# cut -f 1 popular-names.txt | sort | uniq
