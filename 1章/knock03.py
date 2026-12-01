text = "Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics."

words = text.split()

result = [len(word.strip(",.")) for word in words]

print(result)

# Unix command:
# python -c "import re; s='Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics.'; print([len(w) for w in re.findall(r'[A-Za-z]+', s)])"
