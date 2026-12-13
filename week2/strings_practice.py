
def count_vowels(text):
    """Returns the amount of vowels in a word"""
    total = 0
    for ch in text:
        if ch.lower() in "aeiou":
            total += 1
    return total


print(count_vowels("Blackhawks"))   # 2
print(count_vowels("AEIOU"))        # 5
print(count_vowels("rhythm"))       # 0
print(count_vowels(""))             # 0