import gzip
import json
import re
import requests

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

            value = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", value)

            value = re.sub(r"<.*?>", "", value)

            value = re.sub(r"<!--.*?-->", "", value)

            value = re.sub(r"<ref.*?>.*?</ref>", "", value)

            basic_info[key] = value.strip()

flag_file = basic_info["国旗画像"]

url = "https://commons.wikimedia.org/w/api.php"

params = {
    "action": "query",
    "format": "json",
    "prop": "imageinfo",
    "iiprop": "url",
    "titles": "File:" + flag_file
}

response = requests.get(url, params=params)
data = response.json()

pages = data["query"]["pages"]

for page in pages.values():
    if "imageinfo" in page:
        flag_url = page["imageinfo"][0]["url"]
        print(flag_url)
