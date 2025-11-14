from math import sin

a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))
A = int(input("^A = "))
B = int(input("^B = "))
C = int(input("^C = "))

S = 1/2*a*b*sin(C)

print(f"S = 1/2*a*b*sin^C = 1/2*a*c*sin^B = 1/2*b*c*sin^A = {S}")