# Q34: Function that accepts a string and returns the count of uppercase and lowercase characters
def count_case(s):
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    return upper, lower

u, l = count_case("Python Programming 2026")
print(f"Uppercase: {u}, Lowercase: {l}")
