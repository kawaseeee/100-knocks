import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)

        if article["title"] == "イギリス":
            text = article["text"]
            break

categories = re.findall(r"\[\[Category:(.*?)(?:\|.*)?\]\]", text)

for category in categories:
    print(category)
