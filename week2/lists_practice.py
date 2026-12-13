def count_long(words, min_len):
    """Return how many words have at least min_len characters."""
    total = 0
    for word in words:
        if len(word) >= min_len:
            total += 1
    return total


print(count_long(["hi", "hockey", "puck", "goalie"], 5))   # 2
print(count_long([], 3))                                   # 0
print(count_long(["shoot"], 5))   # should be 1

