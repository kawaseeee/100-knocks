import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)

        if article["title"] == "イギリス":
            text = article["text"]
            break

for line in text.splitlines():
    if re.search(r"\[\[Category:", line):
        print(line)
