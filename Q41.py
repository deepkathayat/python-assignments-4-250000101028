# Q41: Import a user-defined module containing a function to calculate the square of a number
import square_module

num = float(input("Enter a number: "))
print(f"Square of {num} is {square_module.square(num)}")
