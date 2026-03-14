with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

with open('input.txt', 'w', encoding='utf-8') as f:
    for line in lines:
        if line.strip() != '100':
            f.write(line)
