def longest_streak(record):
    """gives the longest streak of wins in a record"""
    streak = 0
    best_streak = 0
    for game in record:
        if game.lower() == "w":
            streak += 1
            if streak > best_streak:
                best_streak = streak
        else:
            streak = 0
    return best_streak


print(longest_streak(["W", "W", "L", "W", "W", "W", "L"]))
# 3

print(longest_streak(["L", "L", "L"]))
# 0

print(longest_streak(["W", "W", "W", "W"]))
# 4

print(longest_streak([]))
# 0

print(longest_streak(["W", "L", "W", "L", "W"]))
# 1

print(longest_streak(["W", "W", "W", "L", "W", "W"]))
# 3

print(longest_streak(["L", "W", "W", "L", "W", "W", "W"]))
# 3
