# Q48: Use the math module to calculate the value of a mathematical expression
import math

# Evaluate: sqrt(a^2 + b^2) + sin(pi/2) + log10(100)
a, b = 3, 4
result = math.sqrt(a**2 + b**2) + math.sin(math.pi / 2) + math.log10(100)
print(f"Result of expression: {result:.2f}")
