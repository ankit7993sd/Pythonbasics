# # ARRAYS & STRINGS


# # Arrays

# # Arrays are used to store multiple values in a single variable.

# numbers = [10, 20, 30, 40, 50]

# print(numbers)


# # Practice Question 1

# marks = [95, 88, 76, 91]

# print(marks)


# # Practice Question 2

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# print(cities)



# # Accessing Array Elements

# # Elements can be accessed using their index.

# numbers = [10, 20, 30, 40]

# print(numbers[0])

# print(numbers[2])


# # Practice Question 1

# fruits = ["Apple", "Banana", "Mango"]

# print(fruits[1])


# # Practice Question 2

# subjects = ["Python", "Java", "C++"]

# print(subjects[2])



# # Updating Array Elements

# # Array elements can be modified using their index.

# numbers = [10, 20, 30]

# numbers[1] = 200

# print(numbers)


# # Practice Question 1

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# cities[0] = "Biratnagar"

# print(cities)


# # Practice Question 2

# marks = [80, 85, 90]

# marks[2] = 100

# print(marks)



# # Array Traversal

# # Traversal means visiting every element of an array.

# numbers = [10, 20, 30, 40]

# for num in numbers:
#     print(num)


# numbers = [1, 2, 3, 4, 5]

# for num in numbers:
#     print(num * 2)


# # Practice Question 1

# marks = [70, 80, 90]

# for mark in marks:
#     print(mark)


# # Practice Question 2

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# for city in cities:
#     print(city)



# # Array Length

# # len() returns the total number of elements.

# numbers = [10, 20, 30, 40, 50]

# print(len(numbers))


# # Practice Question 1

# names = ["Ankit", "Rahul", "Aman"]

# print(len(names))


# # Practice Question 2

# subjects = ["Python", "Java"]

# print(len(subjects))



# # Array Slicing

# # Slicing returns a portion of the array.

# numbers = [10, 20, 30, 40, 50, 60]

# print(numbers[1:4])

# print(numbers[:3])

# print(numbers[3:])


# # Practice Question 1

# marks = [90, 80, 70, 60, 50]

# print(marks[1:4])


# # Practice Question 2

# data = [1, 2, 3, 4, 5]

# print(data[2:])



# # Append Method

# # append() adds an element at the end.

# numbers = [10, 20, 30]

# numbers.append(40)

# print(numbers)


# # Practice Question 1

# fruits = ["Apple", "Banana"]

# fruits.append("Mango")

# print(fruits)


# # Practice Question 2

# cities = ["Dharan", "Kathmandu"]

# cities.append("Pokhara")

# print(cities)



# # Insert Method

# # insert() adds an element at a specific index.

# numbers = [10, 20, 40]

# numbers.insert(2, 30)

# print(numbers)


# # Practice Question 1

# colors = ["Red", "Blue"]

# colors.insert(1, "Green")

# print(colors)


# # Practice Question 2

# subjects = ["Python", "C++"]

# subjects.insert(1, "Java")

# print(subjects)



# # Remove Method

# # remove() removes a specific element.

# numbers = [10, 20, 30, 40]

# numbers.remove(30)

# print(numbers)


# # Practice Question 1

# fruits = ["Apple", "Banana", "Mango"]

# fruits.remove("Banana")

# print(fruits)


# # Practice Question 2

# colors = ["Red", "Blue", "Green"]

# colors.remove("Blue")

# print(colors)



# # Pop Method

# # pop() removes an element using its index.

# numbers = [10, 20, 30, 40]

# numbers.pop(1)

# print(numbers)


# # Practice Question 1

# marks = [90, 80, 70]

# marks.pop(0)

# print(marks)


# # Practice Question 2

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# cities.pop(2)

# print(cities)



# # Sort Method

# # sort() arranges elements in ascending order.

# numbers = [50, 10, 40, 20]

# numbers.sort()

# print(numbers)


# numbers.sort(reverse=True)

# print(numbers)


# # Practice Question 1

# marks = [90, 70, 85, 60]

# marks.sort()

# print(marks)


# # Practice Question 2

# values = [5, 1, 8, 2]

# values.sort(reverse=True)

# print(values)



# # Reverse Method

# # reverse() reverses the array.

# numbers = [10, 20, 30, 40]

# numbers.reverse()

# print(numbers)


# # Practice Question 1

# names = ["Ankit", "Rahul", "Aman"]

# names.reverse()

# print(names)


# # Practice Question 2

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# cities.reverse()

# print(cities)



# # Searching In Array

# # Searching is used to find an element.

# numbers = [10, 20, 30, 40]

# target = 30

# for num in numbers:
#     if num == target:
#         print("Found")


# # Practice Question 1

# numbers = [1, 2, 3, 4, 5]

# for num in numbers:
#     if num == 4:
#         print("Found")


# # Practice Question 2

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# for city in cities:
#     if city == "Kathmandu":
#         print("Found")



# # Maximum Value In Array

# # max() returns the largest element.

# numbers = [10, 50, 20, 70]

# print(max(numbers))


# # Practice Question 1

# marks = [90, 80, 95, 88]

# print(max(marks))


# # Practice Question 2

# values = [5, 8, 2, 1]

# print(max(values))



# # Minimum Value In Array

# # min() returns the smallest element.

# numbers = [10, 50, 20, 70]

# print(min(numbers))


# # Practice Question 1

# marks = [90, 80, 95, 88]

# print(min(marks))


# # Practice Question 2

# values = [5, 8, 2, 1]

# print(min(values))



# # Sum Of Array Elements

# # sum() returns the total of all elements.

# numbers = [10, 20, 30, 40]

# print(sum(numbers))


# # Practice Question 1

# marks = [90, 80, 70]

# print(sum(marks))


# # Practice Question 2

# values = [1, 2, 3, 4, 5]

# print(sum(values))



# # Strings

# # Strings are sequences of characters.

# name = "Python"

# print(name)


# # Practice Question 1

# city = "Dharan"

# print(city)


# # Practice Question 2

# country = "Nepal"

# print(country)



# # String Indexing

# # Indexing accesses characters using positions.

# text = "Python"

# print(text[0])

# print(text[5])


# # Practice Question 1

# word = "Programming"

# print(word[3])


# # Practice Question 2

# name = "Ankit"

# print(name[2])



# # String Slicing

# # Slicing extracts part of a string.

# text = "PythonProgramming"

# print(text[0:6])

# print(text[6:])


# # Practice Question 1

# word = "ApnaCollege"

# print(word[0:4])


# # Practice Question 2

# course = "FullStack"

# print(course[4:])



# # Negative Indexing

# # Negative indexes start from the end.

# text = "Apple"

# print(text[-1])

# print(text[-2])


# # Practice Question 1

# word = "Python"

# print(word[-3])


# # Practice Question 2

# city = "Dharan"

# print(city[-1])



# # String Concatenation

# # Concatenation joins strings.

# first_name = "Ankit"
# last_name = "Dhayal"

# full_name = first_name + " " + last_name

# print(full_name)


# # Practice Question 1

# a = "Python"
# b = "Programming"

# print(a + " " + b)


# # Practice Question 2

# city = "New"
# country = "York"

# print(city + " " + country)



# # String Length

# # len() returns the number of characters.

# text = "Python"

# print(len(text))


# # Practice Question 1

# word = "Programming"

# print(len(word))


# # Practice Question 2

# course = "Full Stack Development"

# print(len(course))



# # Upper And Lower Methods

# # upper() converts to uppercase and lower() converts to lowercase.

# text = "python"

# print(text.upper())

# print(text.lower())


# # Practice Question 1

# name = "ankit"

# print(name.upper())


# # Practice Question 2

# city = "DHARAN"

# print(city.lower())



# # Replace Method

# # replace() replaces old text with new text.

# text = "I Love Java"

# print(text.replace("Java", "Python"))


# # Practice Question 1

# message = "Hello World"

# print(message.replace("World", "Python"))


# # Practice Question 2

# course = "Java Course"

# print(course.replace("Java", "Python"))



# # Find Method

# # find() returns the index of first occurrence.

# text = "Python Programming"

# print(text.find("Programming"))


# # Practice Question 1

# word = "Apna College"

# print(word.find("College"))


# # Practice Question 2

# course = "Full Stack"

# print(course.find("Stack"))



# # Count Method

# # count() counts occurrences of a substring.

# text = "Hello Hello Hello"

# print(text.count("Hello"))


# # Practice Question 1

# word = "banana"

# print(word.count("a"))


# # Practice Question 2

# sentence = "Python Python Java"

# print(sentence.count("Python"))



# # Startswith Method

# # startswith() checks the starting characters.

# text = "Python Programming"

# print(text.startswith("Python"))


# # Practice Question 1

# name = "Ankit"

# print(name.startswith("A"))


# # Practice Question 2

# city = "Dharan"

# print(city.startswith("D"))



# # Endswith Method

# # endswith() checks the ending characters.

# text = "Python.pdf"

# print(text.endswith(".pdf"))


# # Practice Question 1

# name = "Ankit"

# print(name.endswith("it"))


# # Practice Question 2

# course = "Python Programming"

# print(course.endswith("Programming"))



# # Palindrome String

# # A palindrome reads the same forward and backward.

# text = "madam"

# if text == text[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# # Practice Question 1

# word = "level"

# if word == word[::-1]:
#     print("Palindrome")


# # Practice Question 2

# word = "python"

# if word == word[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")