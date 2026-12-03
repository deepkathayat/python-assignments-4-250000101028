# Q23: Write a function to calculate the average of a list of numbers
def calculate_average(lst):
    return sum(lst) / len(lst) if lst else 0

nums = [10, 20, 30, 40, 50]
print("Average:", calculate_average(nums))
