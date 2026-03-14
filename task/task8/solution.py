with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
steps = []

for line in lines:
    clean_line = line.strip()
    number = int(clean_line)
    steps.append(number)

day_is_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
monthly_averages = []
start = 0
for days in day_is_month:
    month_steps = steps[start: start + days]
    total = 0
    for one_day in month_steps:
        total += one_day
    avg = total / days
    monthly_averages.append(avg)
    start += days

with open('output.txt', 'w', encoding='utf-8') as f:
    for avg in monthly_averages:
        f.write(str(avg) + '\n')