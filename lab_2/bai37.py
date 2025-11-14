words = []
while True:
    w = input("Nhập từ (Enter để dừng): ")
    if w == "":
        break
    if w not in words:
        words.append(w)
print("Các từ đã nhập (loại trùng):")
for w in words:
    print(w)