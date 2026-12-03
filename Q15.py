# Q15: Write a function to check whether a number is even or odd
def check_even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

num = int(input("Enter an integer: "))
print(f"{num} is {check_even_odd(num)}")
