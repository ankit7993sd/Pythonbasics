# LECTURE 1 - PYTHON BASICS


# What is Python

Python is a simple, high-level, and easy-to-learn programming language.

print("Hello World")

print("Welcome to Python Programming")

# Variables

Variables are used to store data in memory.

name = "Ankit"
age = 17

print(name)
print(age)


# Data Types

Data types define the type of value stored in a variable.

number = 100
decimal = 99.5
name = "Ankit"
is_student = True

print(type(number))
print(type(decimal))
print(type(name))
print(type(is_student))


# Practice Question 1

price = 250.75

print(type(price))


# Practice Question 2

language = "Python"

print(type(language))



# Integer

Integer stores whole numbers.


# Float

Float stores decimal values.



# String

String stores text data.



# Boolean

Boolean stores True or False.


# None Type

None represents no value.

# Comments



# Arithmetic Operators

Arithmetic operators perform mathematical operations.

a = 20
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)


number = 15

print(number + 5)
print(number - 3)


# Practice Question 1

length = 10
width = 5

area = length * width

print(area)


# Practice Question 2

radius = 7

print(3.14 * radius * radius)



# Relational Operators

Relational operators compare values.

a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# Practice Question 1

x = 50
y = 50

print(x == y)


# Practice Question 2

marks = 80

print(marks >= 40)



# Assignment Operators

Assignment operators update variable values.

a = 10

a += 5
print(a)

a -= 2
print(a)

a *= 3
print(a)

a /= 2
print(a)


# Practice Question 1

salary = 10000

salary += 2000

print(salary)


# Practice Question 2

score = 100

score -= 10

print(score)



# Logical Operators

Logical operators combine conditions.

a = True
b = False

print(a and b)
print(a or b)
print(not a)


age = 18
has_id = True

print(age >= 18 and has_id)


# Practice Question 1

print(True and True)


# Practice Question 2

print(False or True)



# Type Conversion

Python automatically converts compatible data types.

a = 10
b = 5.5

print(a + b)


num1 = 100
num2 = 25.5

print(num1 + num2)


# Practice Question 1

x = 15
y = 10.0

print(x + y)


# Practice Question 2

a = 5
b = 2.5

print(a + b)



# Type Casting

Type casting converts one data type into another.

num = "100"

print(int(num))


price = "99.99"

print(float(price))


marks = 95

print(str(marks))


# Practice Question 1

age = "18"

print(int(age) + 2)


# Practice Question 2

number = 50

print(float(number))



# Input Function

Input function is used to take input from the user.

name = input("Enter your name: ")

print(name)


age = int(input("Enter your age: "))

print(age)


price = float(input("Enter product price: "))

print(price)


# Practice Question 1

city = input("Enter your city: ")

print(city)


# Practice Question 2

course = input("Enter your course: ")

print(course)



# Practice Question - Sum of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)



# Practice Question - Area of Square

side = float(input("Enter side of square: "))

area = side * side

print(area)



# Practice Question - Average of Two Numbers

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

average = (a + b) / 2

print(average)



# Practice Question - Greater Than Or Equal To

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a >= b)



# LECTURE 2 - STRINGS AND CONDITIONAL STATEMENTS


# Strings

String is a sequence of characters enclosed in quotes.

name = "Python"

print(name)


message = "Welcome to Programming"

print(message)


# Practice Question 1

college = "ABC College"

print(college)


# Practice Question 2

city = "Dharan"

print(city)



# String Concatenation

Concatenation joins two or more strings.

first_name = "Ankit"
last_name = "Dhayal"

full_name = first_name + " " + last_name

print(full_name)


greeting = "Hello"
user = "Ankit"

print(greeting + " " + user)


# Practice Question 1

a = "Python"
b = "Programming"

print(a + " " + b)


# Practice Question 2

city = "New"
country = "York"

print(city + " " + country)



# String Length

len() returns the total number of characters.

name = "Python"

print(len(name))


sentence = "I Love Coding"

print(len(sentence))


# Practice Question 1

word = "Programming"

print(len(word))


# Practice Question 2

course = "Python Full Course"

print(len(course))



# String Indexing

Indexing is used to access characters using position numbers.

name = "Python"

print(name[0])
print(name[1])
print(name[5])


word = "Programming"

print(word[3])


# Practice Question 1

city = "Dharan"

print(city[2])


# Practice Question 2

country = "Nepal"

print(country[4])



# String Slicing

Slicing extracts a part of a string.

text = "PythonProgramming"

print(text[0:6])


print(text[6:17])


name = "ApnaCollege"

print(name[0:4])

print(name[4:])


# Practice Question 1

course = "FullStack"

print(course[0:4])


# Practice Question 2

language = "JavaScript"

print(language[4:10])



# Negative Indexing

Negative indexing starts counting from the end.

text = "Apple"

print(text[-1])
print(text[-2])


word = "Python"

print(word[-3:])


# Practice Question 1

city = "Dharan"

print(city[-2])


# Practice Question 2

country = "Nepal"

print(country[-3:])



# String Methods

Methods are built-in functions that work on strings.

message = "i am learning python"

print(message.capitalize())


text = "Python Programming"

print(text.replace("Python", "Java"))


sentence = "I am a coder"

print(sentence.find("coder"))


price = "$$$100"

print(price.count("$"))


# Practice Question 1

name = "ankit"

print(name.capitalize())


# Practice Question 2

message = "Hello Hello Hello"

print(message.count("Hello"))



# Conditional Statements

Conditional statements execute code based on conditions.

age = 20

if age >= 18:
    print("Adult")


marks = 75

if marks >= 40:
    print("Pass")
else:
    print("Fail")


# Practice Question 1

number = 10

if number > 0:
    print("Positive")
else:
    print("Negative")


# Practice Question 2

salary = 50000

if salary >= 30000:
    print("Eligible")
else:
    print("Not Eligible")



# If-Elif-Else

Used when multiple conditions need to be checked.

marks = 92

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
else:
    print("Grade D")


percentage = 65

if percentage >= 80:
    print("Excellent")
elif percentage >= 60:
    print("Good")
else:
    print("Needs Improvement")


# Practice Question 1

age = 25

if age >= 60:
    print("Senior Citizen")
elif age >= 18:
    print("Adult")
else:
    print("Minor")


# Practice Question 2

temperature = 35

if temperature > 40:
    print("Very Hot")
elif temperature > 25:
    print("Pleasant")
else:
    print("Cold")



# Practice Question - Odd Or Even

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")



# Practice Question - Greatest Of Three Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)



# Practice Question - Multiple Of 7

number = int(input("Enter a number: "))

if number % 7 == 0:
    print("Multiple of 7")
else:
    print("Not a Multiple of 7")
    