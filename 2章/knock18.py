from collections import Counter

with open("popular-names.txt", "r", encoding="utf-8") as f:
    names = [line.strip().split("\t")[0] for line in f]

counts = Counter(names)

for name, count in counts.most_common():
    print(count, name)

# Unix command:
# cut -f 1 popular-names.txt | sort | uniq -c | sort -nr
