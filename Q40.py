# Q40: Demonstrate how local variables behave when two different functions use the same name
def func_one():
    value = 10
    print("Inside func_one, value =", value)

def func_two():
    value = 99
    print("Inside func_two, value =", value)

func_one()
func_two()
