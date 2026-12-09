n = int(input("how many numbers do you want to enter?: "))
total = 0
biggest = None
for i in range(n):
    num = int(input("what number do you want to add?: "))
    total += num
    if biggest is None or biggest < num:
        biggest = num
if n > 0:
    print(f"the total is {total}")
    print(f"the average is {total/n}")
    print(f"the biggest number is {biggest}")
else: 
    print("no numbers added")
