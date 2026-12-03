# Q09: Calculate sine, cosine, and tangent for a given angle
import math

deg = float(input("Enter angle in degrees: "))
rad = math.radians(deg)

print(f"sin({deg}°) = {math.sin(rad):.4f}")
print(f"cos({deg}°) = {math.cos(rad):.4f}")
print(f"tan({deg}°) = {math.tan(rad):.4f}")
