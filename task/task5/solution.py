try:
    with open('input.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        numbers = []
        for line in lines:
                numbers.append(int(line))

    if len(numbers) != 3:
        with open('output.txt', 'w', encoding='utf-8') as f:
            f.write("Ошибка: ожидалось 3 числа")
    else:
        a, b, c = numbers[0], numbers[1], numbers[2]

        try:
            result = (a / b) + c
            with open('output.txt', 'w', encoding='utf-8') as f:
                f.write(str(result))
        except ZeroDivisionError:
            with open('output.txt', 'w', encoding='utf-8') as f:
                f.write("Ошибка: делить на ноль нельзя")

except ValueError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write("Ошибка: в файле не число")
except FileNotFoundError:
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write("Ошибка: файл не найден")