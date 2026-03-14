import os
os.makedirs('simple', exist_ok=True)

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

even_lines = []
i = 1
for line in lines:
    if i % 2 == 0:
        even_lines.append(line)
    i = i + 1

with open('simple/output.txt', 'w', encoding='utf-8') as f:
    f.writelines(even_lines)