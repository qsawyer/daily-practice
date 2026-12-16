def positive_numbers(lst):
    """adds positive numbers from a list to a new list"""
    results = []
    for num in lst:
        if num > 0:
            results.append(num)
    return results

print(positive_numbers([3, -2, 0, 7, -8, 4]))  # [3, 7, 4]
print(positive_numbers([-1, -2, -3]))           # []
print(positive_numbers([]))                     # []
print(positive_numbers([5, 5, 0, 1]))           # [5, 5, 1]