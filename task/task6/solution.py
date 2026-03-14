try:
    with open('input.txt', 'r', encoding='utf-8') as f:
        first_line = f.readline()
        number = int(first_line.strip())

        other_lines = f.readlines()
        actual_lines = 0
        for line in other_lines:
            actual_lines += 1
    with open('output.txt', 'w', encoding='utf-8') as f:
        if actual_lines == number:
            f.write('YES')
        else:
            f.write('NO')
except FileNotFoundError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write('ERROR')