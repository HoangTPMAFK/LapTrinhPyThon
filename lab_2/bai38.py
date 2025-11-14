nums = []
while True:
    line = input("Nhập số (Enter để dừng): ")
    if line == "":
        break
    nums.append(int(line))
neg = [x for x in nums if x < 0]
zero = [x for x in nums if x == 0]
pos = [x for x in nums if x > 0]
print("Kết quả:", neg + zero + pos)
