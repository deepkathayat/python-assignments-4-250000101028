# Q32: Function to demonstrate variable-length arguments using *args
def add_all(*args):
    return sum(args)

print("Sum of 2 numbers:", add_all(10, 20))
print("Sum of 5 numbers:", add_all(1, 2, 3, 4, 5))
