import os
import csv
import zipfile
import requests
import re
from io import BytesIO
from openai import OpenAI

client = OpenAI()

url = "https://huggingface.co/datasets/nlp-waseda/JMMLU/resolve/main/JMMLU.zip"

subject = "japanese_history"

MAX_QUESTIONS = 20

response = requests.get(url)
response.raise_for_status()

with zipfile.ZipFile(BytesIO(response.content)) as z:
    filename = f"JMMLU/test/{subject}.csv"

    with z.open(filename) as f:
        reader = csv.DictReader(
            (line.decode("utf-8-sig") for line in f)
        )
        questions = list(reader)

if MAX_QUESTIONS is not None:
    questions = questions[:MAX_QUESTIONS]

correct = 0
results = []

for i, q in enumerate(questions, 1):
    prompt = f"""
次の問題に解答してください。
選択肢の中から正しいものを1つ選んでください。

問題：{q['question']}

A：{q['A']}
B：{q['B']}
C：{q['C']}
D：{q['D']}

回答はA、B、C、Dのいずれか1文字だけにしてください。
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )

    answer_text = response.output_text.strip()

    match = re.search(r"\b([ABCD])\b", answer_text.upper())

    if match:
        predicted = match.group(1)
    else:
        predicted = "不明"

    correct_answer = q["answer"].strip().upper()

    if predicted == correct_answer:
        correct += 1

    results.append({
        "question": q["question"],
        "predicted": predicted,
        "correct_answer": correct_answer,
        "result": predicted == correct_answer
    })

    print(f"{i}問目：予測={predicted} 正解={correct_answer}")

accuracy = correct / len(questions) * 100

print("\n===== 評価結果 =====")
print(f"科目：{subject}")
print(f"問題数：{len(questions)}")
print(f"正解数：{correct}")
print(f"正解率：{accuracy:.2f}%")

os.makedirs("outputs", exist_ok=True)

with open("outputs/knock42_results.csv", "w",
          newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "question",
            "predicted",
            "correct_answer",
            "result"
        ]
    )
    writer.writeheader()
    writer.writerows(results)
