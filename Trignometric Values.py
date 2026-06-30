import math
angle = float(input("Enter angle in degrees: "))
angle = angle * math.pi / 180
print("Sin =", round(math.sin(angle), 2))
print("Cos =", round(math.cos(angle), 2))
print("Tan =", round(math.tan(angle), 2))