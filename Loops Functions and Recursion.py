# LECTURE 5 - LOOPS


# While Loop

# A while loop executes as long as the condition is True.

i = 1

while i <= 5:
    print(i)
    i += 1


count = 10

while count >= 1:
    print(count)
    count -= 1


# Practice Question 1

num = 1

while num <= 100:
    print(num)
    num += 1


# Practice Question 2

num = 100

while num >= 1:
    print(num)
    num -= 1



# Multiplication Table Using While Loop

# A while loop can be used to generate multiplication tables.

n = 5
i = 1

while i <= 10:
    print(n * i)
    i += 1


# Practice Question 1

n = 7
i = 1

while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1


# Practice Question 2

n = 12
i = 1

while i <= 10:
    print(n * i)
    i += 1



# Searching In A List

# A loop can be used to search for an element.

numbers = [1, 4, 9, 16, 25, 36, 49]

x = 25

i = 0

while i < len(numbers):
    if numbers[i] == x:
        print("Found")
    i += 1


# Practice Question 1

data = [10, 20, 30, 40]

search = 30

i = 0

while i < len(data):
    if data[i] == search:
        print("Found")
    i += 1


# Practice Question 2

cities = ["Dharan", "Kathmandu", "Pokhara"]

search = "Pokhara"

i = 0

while i < len(cities):
    if cities[i] == search:
        print("Found")
    i += 1



# Break Statement

# break immediately terminates the loop.

i = 1

while i <= 10:
    if i == 5:
        break

    print(i)
    i += 1


for i in range(1, 11):
    if i == 7:
        break

    print(i)


# Practice Question 1

for num in range(1, 20):
    if num == 10:
        break

    print(num)


# Practice Question 2

i = 1

while True:
    if i == 4:
        break

    print(i)
    i += 1



# Continue Statement

# continue skips the current iteration.

for i in range(1, 11):
    if i % 3 == 0:
        continue

    print(i)


for i in range(1, 11):
    if i == 5:
        continue

    print(i)


# Practice Question 1

for i in range(1, 21):
    if i % 2 == 0:
        continue

    print(i)


# Practice Question 2

for i in range(1, 11):
    if i == 3:
        continue

    print(i)



# For Loop

# A for loop is used to iterate over sequences.

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)


name = "Python"

for char in name:
    print(char)


# Practice Question 1

numbers = [10, 20, 30, 40]

for number in numbers:
    print(number)


# Practice Question 2

cities = ["Dharan", "Kathmandu", "Pokhara"]

for city in cities:
    print(city)



# For Loop With Else

# else executes when the loop finishes normally.

for i in range(1, 6):
    print(i)

else:
    print("Loop Finished")


for char in "Python":
    print(char)

else:
    print("Completed")


# Practice Question 1

for i in range(3):
    print(i)

else:
    print("Done")


# Practice Question 2

for item in ["A", "B", "C"]:
    print(item)

else:
    print("Finished")



# Search Using For Loop

# for loop can be used to search elements.

numbers = [1, 4, 9, 16, 25, 36]

x = 25

for num in numbers:
    if num == x:
        print("Found")


# Practice Question 1

data = [10, 20, 30, 40]

for item in data:
    if item == 20:
        print("Found")


# Practice Question 2

cities = ["Dharan", "Kathmandu", "Pokhara"]

for city in cities:
    if city == "Kathmandu":
        print("Found")



# Range Function

# range() generates a sequence of numbers.

for i in range(5):
    print(i)


for i in range(1, 11):
    print(i)


for i in range(10, 0, -1):
    print(i)


# Practice Question 1

for i in range(2, 21, 2):
    print(i)


# Practice Question 2

for i in range(1, 51, 5):
    print(i)



# Pass Statement

# pass is a placeholder that does nothing.

for i in range(5):
    pass


if True:
    pass


# Practice Question 1

for i in range(10):
    pass


# Practice Question 2

if 5 > 2:
    pass



# Sum Of First N Numbers

# Find the sum of first n natural numbers.

n = 10

sum = 0
i = 1

while i <= n:
    sum += i
    i += 1

print(sum)


# Practice Question 1

n = 5

total = 0

for i in range(1, n + 1):
    total += i

print(total)


# Practice Question 2

n = 20

total = 0

for i in range(1, n + 1):
    total += i

print(total)



# Factorial Using Loop

# Factorial is the product of all positive integers up to n.

n = 5

fact = 1

for i in range(1, n + 1):
    fact *= i

print(fact)


# Practice Question 1

n = 6

fact = 1

for i in range(1, n + 1):
    fact *= i

print(fact)


# Practice Question 2

n = 7

fact = 1

for i in range(1, n + 1):
    fact *= i

print(fact)



# LECTURE 6 - FUNCTIONS AND RECURSION


# Functions

# Functions are reusable blocks of code.

def greet():
    print("Hello World")

greet()


def welcome():
    print("Welcome To Python")

welcome()


# Practice Question 1

def show_name():
    print("Ankit")

show_name()


# Practice Question 2

def show_course():
    print("Python Programming")

show_course()



# Function With Parameters

# Parameters allow values to be passed into functions.

def greet(name):
    print("Hello", name)

greet("Ankit")


def add(a, b):
    print(a + b)

add(10, 20)


# Practice Question 1

def square(num):
    print(num * num)

square(5)


# Practice Question 2

def multiply(a, b):
    print(a * b)

multiply(4, 6)



# Return Statement

# return sends a value back from a function.

def add(a, b):
    return a + b

result = add(10, 20)

print(result)


def square(num):
    return num * num

print(square(8))


# Practice Question 1

def cube(num):
    return num ** 3

print(cube(3))


# Practice Question 2

def subtract(a, b):
    return a - b

print(subtract(20, 5))



# Default Parameters

# Default parameters are used when no argument is passed.

def greet(name="User"):
    print("Hello", name)

greet()

greet("Ankit")


def country(name="Nepal"):
    print(name)

country()

country("India")


# Practice Question 1

def city(name="Dharan"):
    print(name)

city()


# Practice Question 2

def language(name="Python"):
    print(name)

language()



# Practice Question - Print List Elements

# Print all elements of a list using a function.

def print_list(items):
    for item in items:
        print(item)

print_list([10, 20, 30, 40])


# Practice Question 1

def display_names(names):
    for name in names:
        print(name)

display_names(["Ankit", "Rahul", "Aman"])




def show_marks(marks):
    for mark in marks:
        print(mark)

show_marks([90, 80, 70])



# Find the length of a list using a function.

def list_length(items):
    return len(items)

print(list_length([1, 2, 3, 4, 5]))

print(list_length(["Python", "Java"]))



print(list_length([10, 20, 30]))




# Find factorial using a function.

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact

print(factorial(5))


# Practice Question 1

print(factorial(6))


# Practice Question 2

print(factorial(7))



# Practice Question - USD To INR Converter

# Convert USD to INR using a function.

def usd_to_inr(usd):
    return usd * 86

print(usd_to_inr(10))


# Practice Question 1

print(usd_to_inr(25))


# Practice Question 2

print(usd_to_inr(100))



# Recursion

# Recursion is when a function calls itself.

def countdown(n):
    if n == 0:
        return

    print(n)

    countdown(n - 1)

countdown(5)


def show_numbers(n):
    if n == 0:
        return

    show_numbers(n - 1)

    print(n)

show_numbers(5)


# Practice Question 1

countdown(3)


# Practice Question 2

show_numbers(3)



# Recursive Factorial

# Factorial can also be calculated using recursion.

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))


# Practice Question 1

print(factorial(6))


# Practice Question 2

print(factorial(7))



# Recursive Sum Of N Natural Numbers

# Calculate the sum of first n natural numbers.

def sum_n(n):
    if n == 0:
        return 0

    return n + sum_n(n - 1)

print(sum_n(5))


# Practice Question 1

print(sum_n(10))


# Practice Question 2

print(sum_n(20))



# Recursive List Traversal

# Print all elements of a list recursively.

def print_list(lst, index=0):
    if index == len(lst):
        return

    print(lst[index])

    print_list(lst, index + 1)

print_list([10, 20, 30, 40])


# Practice Question 1

print_list(["Python", "Java", "C++"])


# Practice Question 2

print_list([1, 2, 3, 4, 5])