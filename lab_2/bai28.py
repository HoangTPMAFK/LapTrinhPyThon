month = input("Nhập tên tháng bằng tiếng Anh: ").lower() 
days = { "january": 31, "february": "28 hoặc 29", "march": 31, "april": 30, "may": 31, "june": 30, "july": 31, "august": 31, "september": 30, "october": 31, "november": 30, "december": 31 } 
if month in days: 
    print("Tháng", month, "có", days[month], "ngày") 
else: 
    print("Tên tháng không hợp lệ.")