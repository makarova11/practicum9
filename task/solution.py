with open('input.txt', 'r', encoding='utf-8') as f:
    text = f.read()
    result = text.upper()

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(result)