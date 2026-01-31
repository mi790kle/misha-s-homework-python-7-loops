i: int = 0
prev_num = None
while True:
    num: int = int(input("Enter a number: "))
    if prev_num == None or num > prev_num:
        i += 1
        prev_num = num
        if i == 3:
            break
        continue
    if num <= prev_num:
        i = 1
        prev_num = num