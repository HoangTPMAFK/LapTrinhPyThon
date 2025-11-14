def chuyen_sang_mau_anh(a):
    return a*43560

a = int(input("a = "))
b = int(input("b = "))

S = a*b
print(f"S = a*b = {S} m2 = {chuyen_sang_mau_anh(S)} mau anh")