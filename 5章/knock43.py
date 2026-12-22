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

questions = questions[:MAX_QUESTIONS]

correct = 0
results = []

for i, q in enumerate(questions, 1):

    options = [
        q["A"], q["B"], q["C"], q["D"]
    ]
    correct_answer = q["answer"].strip().upper()

    correct_option = options[ord(correct_answer) - ord("A")]
    other_options = [
        options[j] for j in range(4)
        if j != ord(correct_answer) - ord("A")
    ]

    new_options = other_options + [correct_option]

    prompt = f"""
次の問題に解答してください。
選択肢の中から正しいものを1つ選んでください。

問題：{q['question']}

A：{new_options[0]}
B：{new_options[1]}
C：{new_options[2]}
D：{new_options[3]}

回答はA、B、C、Dのいずれか1文字だけにしてください。
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )

    answer_text = response.output_text.strip()
    match = re.search(r"\b([ABCD])\b", answer_text.upper())

    predicted = match.group(1) if match else "不明"

    is_correct = predicted == "D"

    if is_correct:
        correct += 1

    results.append({
        "question": q["question"],
        "predicted": predicted,
        "correct_answer": "D",
        "result": is_correct
    })

    print(f"{i}問目：予測={predicted} 正解=D")

accuracy = correct / len(questions) * 100

print("\n===== 実験結果 =====")
print(f"科目：{subject}")
print(f"問題数：{len(questions)}")
print(f"正解数：{correct}")
print(f"正解率：{accuracy:.2f}%")

import os
os.makedirs("outputs", exist_ok=True)

with open("outputs/knock43_results.csv", "w",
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
