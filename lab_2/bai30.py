year = int(input("Nhập năm: "))

if year % 400 == 0:
    print(year, "là năm nhuận")
elif year % 100 == 0:
    print(year, "không phải năm nhuận")
elif year % 4 == 0:
    print(year, "là năm nhuận")
else:
    print(year, "không phải năm nhuận")