import spacy
from spacy import displacy
from pathlib import Path

nlp = spacy.load("ja_ginza")

text = "メロスは激怒した。"

doc = nlp(text)

html = displacy.render(doc, style="dep", page=True)

output_dir = Path("4章/output")
output_dir.mkdir(parents=True, exist_ok=True)

with open(output_dir / "knock35.html", "w", encoding="utf-8") as f:
    f.write(html)

print("係り受け木を knock35.html に保存しました。")
