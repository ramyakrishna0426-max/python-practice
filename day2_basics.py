print("Hello, World!")
print("My name is Ramya Krishna Banka")
print("I am learning Python for Software Engineering")
# Variables in Python

name = "Ramya"
age = 25
city = "Austin"
course = "Software Engineering"

print(name)
print(age)
print(city)
print(course)
# Data Types in Python

name = "Ramya"
age = 25
gpa = 3.5
is_graduated = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_graduated))
# Arithmetic Operators in Python

a = 20
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print(a // b)
# Comparison Operators

a = 20
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Logical Operators

a = 20
b = 5

print(a > 10 and b < 10)
print(a > 10 or b > 10)
print(not(a > 10))

# User Input

name = input("Enter your name: ")
city = input("Enter your city: ")

print("Hello", name)
print("You live in", city)

# Type Conversion

age = input("Enter your age: ")

print(type(age))

age = int(age)

print(type(age))
print(age + 5)

# If-else conditions

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

    # Multiple conditions

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")

    # Even or Odd Checker

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

    number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print("Largest number is", num1)
elif num2 > num1:
    print("Largest number is", num2)
else:
    print("Both numbers are equal")