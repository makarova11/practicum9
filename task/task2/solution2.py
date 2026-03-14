with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()  # Читает все строки из файла и возвращает их в виде списка.
result_lines = []
for line in lines:
    if line and line[0].lower() == 'a':
        result_lines.append(line)
with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(result_lines)