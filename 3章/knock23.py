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
    match = re.match(r"^(={2,})\s*(.*?)\s*\1\s*$", line)

    if match:
        level = len(match.group(1)) - 1
        section_name = match.group(2)

        print(f"レベル{level}: {section_name}")
