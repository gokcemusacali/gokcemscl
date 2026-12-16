def find_max_number(numbers):
    max_number = numbers[0]
    for number in numbers:
        if number > max_number:
            max_number=number
    return max_number

result = find_max_number([3, 7, 5, 12, 33, 2])
print(result)
print(find_max_number([100, 4, 57]))
