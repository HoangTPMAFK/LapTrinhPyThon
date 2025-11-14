lst = []
while True:
    n = int(input("Nhập số (0 để dừng): "))
    if n == 0:
        break
    lst.append(n)
lst.sort()
print("Các số đã nhập theo thứ tự tăng dần:")
for num in lst:
    print(num)