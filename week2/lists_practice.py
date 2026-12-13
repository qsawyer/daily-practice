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


def long_words(words, min_len):
    """Return a new list of words with at least min_len characters."""
    results = []
    for word in words:
        if len(word) >= min_len:
            results.append(word)
    return results


print(long_words(["hi", "hockey", "puck", "goalie"], 5))   # ['hockey', 'goalie']
print(long_words(["shoot"], 5))                            # ['shoot']
print(long_words([], 3))                                   # []