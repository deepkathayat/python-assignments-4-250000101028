# Q25: Write a function to find the length of a string without using len()
def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

text = input("Enter a string: ")
print("Length:", string_length(text))
