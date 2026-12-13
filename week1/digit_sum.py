num = int(input("what number do you want to use?: "))
total = 0
while num > 0:
    total += num % 10
    num //= 10
print(f"Digit sum: {total}")
