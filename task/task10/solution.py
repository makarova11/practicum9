with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
current = lines[0].strip()
current_day = int(current[0:2])
current_month = int(current[3:5])
n = int(lines[1])
days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
current_days = 0
for m in range(current_month - 1):
    current_days += days_in_month[m]
current_days = current_days + current_day
result = []
for i in range(n):
    line = lines[2 + i].strip()
    gap = line.split()
    cell_number = gap[0]
    cell_date = gap[1]
    day = int(cell_date[0:2])
    month = int(cell_date[3:5])
    if month == 1:
        day_of_year = day
    elif month == 2:
        day_of_year = 31 + day
    elif month == 3:
        day_of_year = 31 + 28 + day
    elif month == 4:
        day_of_year = 31 + 28 + 31 + day
    elif month == 5:
        day_of_year = 31 + 28 + 31 + 30 + day
    elif month == 6:
        day_of_year = 31 + 28 + 31 + 30 + 31 + day
    elif month == 7:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + day
    elif month == 8:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + 31 + day
    elif month == 9:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + 31 + 31 + day
    elif month == 10:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + 31 + 31 + 30 + day
    elif month == 11:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + day
    elif month == 12:
        day_of_year = 31 + 28 + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + day
    if current_days - day_of_year > 3:
        result.append(cell_number)

with open('output.txt', 'w', encoding='utf-8') as f:
    for number in result:
        f.write(number + '\n')
