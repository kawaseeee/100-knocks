import random


def typoglycemia(text):
    words = text.split()
    result = []

    for word in words:
        if len(word) <= 4:
            result.append(word)
        else:
            middle = list(word[1:-1])
            random.shuffle(middle)
            result.append(word[0] + "".join(middle) + word[-1])

    return " ".join(result)


text = "I couldn't believe that I could actually understand what I was reading : the phenomenal power of the human mind."

print(typoglycemia(text))

# Unix command:
# python -c "import random; s=\"I couldn't believe that I could actually understand what I was reading : the phenomenal power of the human mind.\"; w=s.split(); r=[x if len(x)<=4 else x[0]+''.join(random.sample(x[1:-1],len(x)-2))+x[-1] for x in w]; print(' '.join(r))"
