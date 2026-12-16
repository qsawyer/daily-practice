def second_largest(numbers):
    """keeps track of the second biggest number in a list of numbers"""
    biggest = float("-inf")
    second_biggest = float("-inf")
    for num in numbers:
        if num > second_biggest and num < biggest:
            second_biggest = num
        elif num > biggest:
            second_biggest = biggest
            biggest = num
    if second_biggest == float("-inf"):
        return None
    else:
        return second_biggest

print(second_largest([1, 2, 3, 4, 5]))
# 4

print(second_largest([10, 5, 8, 3]))
# 8

print(second_largest([5, 5, 4, 3]))
# 4

print(second_largest([-10, -5, -3, -8]))
# -5

print(second_largest([7, 7, 7]))
# None

print(second_largest([42]))
# None

print(second_largest([]))
# None

print(second_largest([3, 1, 3, 2, 2]))
# 2

