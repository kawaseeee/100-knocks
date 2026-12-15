import gzip
import json
import re
import html
from collections import Counter
from pathlib import Path
import spacy
import matplotlib.pyplot as plt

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

    return html.unescape(text)


word_count = Counter()

with gzip.open(data_path, "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        article_text = remove_markup(article["text"])

        doc = nlp(article_text)

        for token in doc:
            if not token.is_space and not token.is_punct and token.pos_ != "SYM":
                word_count[token.text] += 1


frequencies = sorted(word_count.values(), reverse=True)

ranks = range(1, len(frequencies) + 1)

plt.figure(figsize=(10, 6))
plt.loglog(ranks, frequencies)

plt.xlabel("Rank")
plt.ylabel("Frequency")
plt.title("Zipf's Law")
plt.grid(True)

plt.savefig(output_dir / "knock39.png")
plt.show()

print("Zipfの法則のグラフを保存しました。")
