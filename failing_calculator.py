def average_ratios(numbers):
    total = 0
    count = 0
    for value in numbers:
        if value == 0:
            continue
        total += 100 / value
        count += 1
    if count == 0:
        return 0
    return total / count

print(average_ratios([10, 5, 0]))
