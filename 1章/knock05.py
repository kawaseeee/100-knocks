def n_gram(sequence, n):
    return [sequence[i:i+n] for i in range(len(sequence) - n + 1)]


text = "I am an NLPer"

# 文字tri-gram
char_trigram = n_gram(text.replace(" ", ""), 3)

# 単語bi-gram
words = text.split()
word_bigram = n_gram(words, 2)

print("文字tri-gram:", char_trigram)
print("単語bi-gram:", word_bigram)

# Unix command:
# python -c "s='I am an NLPer'; print([s.replace(' ','')[i:i+3] for i in range(len(s.replace(' ',''))-2)]); w=s.split(); print([w[i:i+2] for i in range(len(w)-1)])"
