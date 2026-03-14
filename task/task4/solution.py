with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    result = ''
    for line in lines:
        if len(line) > 20:
            result += line

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(result)