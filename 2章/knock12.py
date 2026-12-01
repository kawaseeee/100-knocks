from collections import deque

with open("popular-names.txt", "r", encoding="utf-8") as f:
    last_lines = deque(f, 10)

for line in last_lines:
    print(line, end="")
