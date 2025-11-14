sides = int(input("Nhập số cạnh của hình: ")) 
shapes = { 3: "tam giác", 4: "tứ giác", 5: "ngũ giác", 6: "lục giác", 7: "thất giác", 8: "bát giác", 9: "cửu giác", 10: "thập giác" } 
if sides in shapes: print("Hình có", sides, "cạnh là", shapes[sides]) 
else: print("Không hỗ trợ số cạnh này.")