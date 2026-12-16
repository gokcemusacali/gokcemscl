def count_even_numbers(numbers):
    count_even = 0
    for number in numbers:
        if number % 2 == 0:
            count_even+=1
    return count_even

print(count_even_numbers([3,7,5,12,33,2]))
print(count_even_numbers([4,19,25,16,36]))
