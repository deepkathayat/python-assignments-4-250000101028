# Q50: Import functions from two modules inside a user-defined package
from my_package import string_utils, number_utils

print("Uppercase:", string_utils.to_upper("hello package"))
print("Doubled:", number_utils.double(21))
