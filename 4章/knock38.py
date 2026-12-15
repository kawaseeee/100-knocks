import gzip
import json
import re
import html
import math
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

    return html.unescape(text)


japan_nouns = Counter()

total_nouns = 0

N = 0

df = Counter()

with gzip.open(data_path, "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        N += 1

        article_text = remove_markup(article["text"])
        doc = nlp(article_text)

        nouns = [
            token.text for token in doc
            if token.pos_ == "NOUN"
        ]

        df.update(set(nouns))

        if article["title"] == "日本":
            japan_nouns.update(nouns)
            total_nouns = len(nouns)


results = []

for word, count in japan_nouns.items():
    tf = count / total_nouns

    idf = math.log(N / df[word])

    # TF・IDF
    tfidf = tf * idf

    results.append((word, tf, idf, tfidf))


results.sort(key=lambda x: x[3], reverse=True)

output_path = output_dir / "knock38.txt"

with open(output_path, "w", encoding="utf-8") as f:
    print("単語\tTF\tIDF\tTF-IDF")

    f.write("単語\tTF\tIDF\tTF-IDF\n")

    for word, tf, idf, tfidf in results[:20]:
        line = f"{word}\t{tf:.6f}\t{idf:.6f}\t{tfidf:.6f}"
        print(line)
        f.write(line + "\n")

print(f"\n結果を {output_path} に保存しました。")
