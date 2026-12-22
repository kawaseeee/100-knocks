import tiktoken

text = """
吾輩は猫である。名前はまだ無い。
どこで生れたかとんと見当がつかぬ。
何でも薄暗いじめじめした所でニャーニャー泣いていた事だけは記憶している。
吾輩はここで始めて人間というものを見た。
しかもあとで聞くとそれは書生という人間中で一番獰悪な種族であったそうだ。
"""

encoding = tiktoken.encoding_for_model("gpt-4o-mini")

tokens = encoding.encode(text)

print("文章:")
print(text)

print("トークン数:", len(tokens))
print("トークン:")
print(tokens)
