# Q28: Function to calculate simple interest using arguments and a return statement
def simple_interest(p, r, t):
    return (p * r * t) / 100

si = simple_interest(10000, 7.5, 2)
print(f"Simple Interest: {si:.2f}")
