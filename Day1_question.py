# 1. What are the basic data types available in Python?
# 2. How do you perform type conversion between different data types?
# 3. Can you write an example of a conditional statement in Python?
# 4. How would you handle an exception in a block of code?
# 5. How do you define a function with default parameters?
# 6. Create a list comprehension to generate a list of squares for numbers from 1 to 10.
# 7. What is the difference between a tuple and a list?
# 8. How can you add and remove elements from a set?
# 9. Demonstrate the use of a dictionary with keys and values.
# 10. Write a Python script that takes input from the user and prints out a message based on the input type.


# # 1. What are the basic data types available in Python?
# number: int, float, complex
# booloean: True, False
# set
# sequnce data type: list , tuple, dictionary

# 2. How do you perform type conversion between different data types?
# Implicit and Explicit

# 4. How would you handle an exception in a block of code?
# try except block

# 5. How do you define a function with default parameters?
def fun(a, b =20):
    print(a+b)
fun(20)

# 6. Create a list comprehension to generate a list of squares for numbers from 1 to 10.
square = [i*i for i in range(1,11)]
print(square)