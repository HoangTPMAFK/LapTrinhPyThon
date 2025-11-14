def chuyen_jun_sang_kwh(a):
    return a / 3600000

M = int(input("M = "))
deltaT = int(input("deltaT = "))
C = 4.186
Q = M * C * deltaT
price = chuyen_jun_sang_kwh(Q) * 8.9

print(f"Q = M * C * deltaT = {Q} J = {chuyen_jun_sang_kwh(Q)} kWh")
print(f"price = {price} cent")