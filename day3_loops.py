
# Program 1: Print Hello five times
for i in range(5):
    print("Hello")


# Program 2: Print even numbers
for i in range(2, 21, 2):
    print(i)


# Program 3: Print numbers in reverse
for i in range(10, 0, -1):
    print(i)

    # Program 4: While loop
number = 1

while number <= 10:
    print(number)
    number = number + 1


# Program 5: Even numbers
number = 2

while number <= 20:
    print(number)
    number = number + 2


# Program 6: Break statement
for i in range(1, 11):
    if i == 5:
        break
    print(i)

    # Program 7: Continue statement

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

    # Program 8: Continue statement

for i in range(1, 10):
    if i == 7:
        continue
    print(i)


# Program 9: Even numbers using while

number = 1

while number <= 20:
    if number % 2 == 0:
        print(number)
    number = number + 1


# Program 10: Even numbers using for and if

for number in range(1, 21):
    if number % 2 == 0:
        print(number)

# program 11:sum numbers
total = 0

for i in range(1, 6):
    total = total + i

print(total)

# Program 11: Sum of numbers
total = 0

for i in range(1, 11):
    total = total + i

print( total)

# program 12: Multiplication table of 2
number = 2

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

# program 13 : Table 5

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)