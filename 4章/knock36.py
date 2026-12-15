
import gzip
import json
import re
import html
from collections import Counter
from pathlib import Path
import spacy

nlp = spacy.load("ja_ginza")

data_path = Path(__file__).resolve().parent.parent / "jawiki-country.json.gz"

output_dir = Path(__file__).resolve().parent / "output"
output_dir.mkdir(parents=True, exist_ok=True)

def remove_markup(text):

    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<ref[^>]*/>", "", text)

    while re.search(r"\{\{[^{}]*\}\}", text):
        text = re.sub(r"\{\{[^{}]*\}\}", "", text)

    text = re.sub(r"\[\[(?:ファイル|File|画像|カテゴリ|Category):.*?\]\]", "", text)

    text = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", text)
  
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)

    text = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", text)

    text = re.sub(r"<[^>]+>", "", text)

    text = html.unescape(text)

    return text


word_count = Counter()

with gzip.open(data_path, "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)

        article_text = remove_markup(article["text"])

        doc = nlp(article_text)

        for token in doc:
            if not token.is_space and not token.is_punct and token.pos_ != "SYM":
                word_count[token.text] += 1


result = word_count.most_common(20)

for word, count in result:
    print(word, count, sep="\t")

output_path = output_dir / "knock36.txt"

with open(output_path, "w", encoding="utf-8") as f:
    for word, count in result:
        f.write(f"{word}\t{count}\n")

print(f"\n結果を {output_path} に保存しました。")
