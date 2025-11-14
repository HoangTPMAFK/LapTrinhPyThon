numbers = input("Nhập các số, cách nhau bởi dấu phẩy: ")
nums = [int(x) for x in numbers.split(",")]
odds = [x for x in nums if x % 2 != 0]