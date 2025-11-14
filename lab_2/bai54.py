def format_word_list(words):
    if not words:
        return ""
    elif len(words) == 1:
        return words[0]
    elif len(words) == 2:
        return words[0] + " and " + words[1]
    else:
        # Nối tất cả trừ từ cuối bằng dấu phẩy, sau đó thêm ", and <từ cuối>"
        return ", ".join(words[:-1]) + " and " + words[-1]

# Chương trình chính
print("Nhập các từ (mỗi từ trên một dòng, nhấn Enter hai lần để kết thúc):")
words = []
while True:
    word = input().strip()
    if word == "":
        break
    words.append(word)

formatted = format_word_list(words)
print("Kết quả:", formatted)