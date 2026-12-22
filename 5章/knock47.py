from openai import OpenAI
import os

client = OpenAI()

with open(
    "outputs/knock46_results.txt",
    "r",
    encoding="utf-8"
) as f:
    senryu = f.read()

prompt = f"""
あなたは川柳の評価者です。

以下の川柳10個について、それぞれの面白さを
10段階（1点～10点）で評価してください。

評価基準：
・意外性
・共感性
・表現の面白さ
・ユーモア

各川柳について、点数と簡単な理由を説明してください。

【評価対象】
{senryu}

最後に、10作品の平均点も計算してください。
"""

response = client.responses.create(
    model="gpt-4o-mini",
    input=prompt
)

print("===== 川柳の評価結果 =====")
print(response.output_text)

os.makedirs("outputs", exist_ok=True)

with open(
    "outputs/knock47_results.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(response.output_text)
