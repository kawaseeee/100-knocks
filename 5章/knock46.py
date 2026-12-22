from openai import OpenAI

client = OpenAI()

theme = "大学生の日常"

prompt = f"""
あなたは川柳を作る作家です。

お題「{theme}」について、
五・七・五のリズムを意識した川柳を10個作成してください。

それぞれの川柳には番号を付けてください。
大学生の日常を題材に、面白く共感できる作品にしてください。
"""

response = client.responses.create(
    model="gpt-4o-mini",
    input=prompt
)

print("===== 川柳10選 =====")
print(response.output_text)

import os

os.makedirs("outputs", exist_ok=True)

with open(
    "outputs/knock46_results.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(response.output_text)
