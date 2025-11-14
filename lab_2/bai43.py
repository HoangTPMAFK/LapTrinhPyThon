def compare_strings(s1, s2):
    if len(s1) > len(s2):
        print(s1)
    elif len(s2) > len(s1):
        print(s2)
    else:
        print(s1)
        print(s2)
a = input("Nhập chuỗi 1: ")
b = input("Nhập chuỗi 2: ")
compare_strings(a, b)
