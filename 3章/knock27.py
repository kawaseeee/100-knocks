import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)

        if article["title"] == "イギリス":
            text = article["text"]
            break

pattern = r"\{\{基礎情報.*?\n(.*?)\n\}\}"
match = re.search(pattern, text, re.DOTALL)

basic_info = {}

if match:
    for line in match.group(1).splitlines():
        field = re.match(r"\|(.+?)\s*=\s*(.*)", line)

        if field:
            key = field.group(1)
            value = field.group(2)

            value = re.sub(r"'{2,5}", "", value)

            value = re.sub(r"\[\[(?:[^|\]]*\|)?([^|\]]+)\]\]", r"\1", value)

            basic_info[key] = value

for key, value in basic_info.items():
    print(key, ":", value)
