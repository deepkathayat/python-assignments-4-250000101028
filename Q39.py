# Q39: Modify a global variable inside a function using the global keyword
counter = 0

def increment():
    global counter
    counter += 1

print("Before:", counter)
increment()
increment()
print("After calling increment() twice:", counter)
