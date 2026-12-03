# Q27: Function that accepts three numbers and returns the greatest number
def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

print("Greatest of (18, 42, 31):", greatest(18, 42, 31))
