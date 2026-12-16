def remove_duplicates(numbers):
    """takes a list and creates a copy with duplicates removed"""
    new_numbers = []
    for num in numbers:
        if num not in new_numbers:
            new_numbers.append(num)
    return new_numbers

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))
# [1, 2, 3, 4, 5]

print(remove_duplicates([5, 3, 5, 2, 3, 1]))
# [5, 3, 2, 1]

print(remove_duplicates([7, 7, 7, 7]))
# [7]

print(remove_duplicates([]))
# []

print(remove_duplicates([0, -1, 0, -2, -1]))
# [0, -1, -2]