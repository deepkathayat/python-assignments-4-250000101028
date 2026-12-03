# Q37: Demonstrate the use of global variables inside a function
global_var = "I am a global variable"

def show_global():
    print("Inside function:", global_var)

show_global()
print("Outside function:", global_var)
