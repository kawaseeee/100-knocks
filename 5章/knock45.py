from openai import OpenAI

# OpenAI APIクライアントを作成
client = OpenAI()

prompt1 = """
つばめちゃんは渋谷駅から東急東横線に乗り、
自由が丘駅で乗り換えました。

東急大井町線の大井町方面の電車に乗り換えたとき、
各駅停車に乗車すべきところ、間違えて急行に乗車して
しまったことに気付きました。

自由が丘の次の急行停車駅で降車し、
反対方向の電車で一駅戻った駅がつばめちゃんの目的地でした。

目的地の駅の名前を答えてください。
"""

response1 = client.responses.create(
    model="gpt-4o-mini",
    input=prompt1
)

print("===== 1回目の回答 =====")
print(response1.output_text)

prompt2 = """
さらに、つばめちゃんが自由が丘駅で乗り換えたとき、
先ほどとは反対方向の急行電車に間違って乗車してしまった
場合を考えます。

目的地の駅に向かうため、自由が丘の次の急行停車駅で
降車した後、反対方向の各駅停車に乗車した場合、
何駅先の駅で降りれば良いでしょうか？
"""

response2 = client.responses.create(
    model="gpt-4o-mini",
    previous_response_id=response1.id,
    input=prompt2
)

print("\n===== 2回目の回答 =====")
print(response2.output_text)
