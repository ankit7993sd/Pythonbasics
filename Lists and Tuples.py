# # LECTURE 3 - LISTS AND TUPLES


# # Lists

# # Lists are used to store multiple values in a single variable.

# marks = [95, 88, 76, 91, 85]

# print(marks)

# print(marks[0])

# print(marks[2])


# # Practice Question 1

# fruits = ["Apple", "Banana", "Mango"]

# print(fruits)


# # Practice Question 2

# numbers = [10, 20, 30, 40, 50]

# print(len(numbers))



# # List Indexing

# # Indexing is used to access elements using their position.

# students = ["Ankit", "Rahul", "Rohit", "Aman"]

# print(students[0])

# print(students[3])


# # Practice Question 1

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# print(cities[1])


# # Practice Question 2

# subjects = ["Python", "Java", "C++"]

# print(subjects[2])



# # List Slicing

# # Slicing is used to access a part of a list.

# numbers = [10, 20, 30, 40, 50, 60]

# print(numbers[1:4])

# print(numbers[:3])

# print(numbers[3:])


# # Practice Question 1

# marks = [90, 80, 70, 60, 50]

# print(marks[1:4])


# # Practice Question 2

# values = [1, 2, 3, 4, 5, 6]

# print(values[2:5])



# # List Methods

# # List methods are built-in functions used to modify lists.

# numbers = [5, 2, 8, 1]

# numbers.append(10)

# print(numbers)

# numbers.sort()

# print(numbers)


# numbers.reverse()

# print(numbers)


# # Practice Question 1

# fruits = ["Apple", "Banana"]

# fruits.append("Mango")

# print(fruits)


# # Practice Question 2

# numbers = [40, 10, 20, 30]

# numbers.sort()

# print(numbers)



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

# cities = ["Dharan", "Pokhara"]

# cities.insert(1, "Kathmandu")

# print(cities)



# # Remove Method

# # remove() removes the first occurrence of an element.

# numbers = [10, 20, 30, 20]

# numbers.remove(20)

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

# numbers.pop(2)

# print(numbers)


# # Practice Question 1

# cities = ["Dharan", "Kathmandu", "Pokhara"]

# cities.pop(1)

# print(cities)


# # Practice Question 2

# marks = [90, 80, 70]

# marks.pop(0)

# print(marks)



# # Practice Question - Favorite Movies

# movies = []

# movies.append(input("Enter Movie 1: "))
# movies.append(input("Enter Movie 2: "))
# movies.append(input("Enter Movie 3: "))

# print(movies)



# # Practice Question - Palindrome List

# data = [1, 2, 3, 2, 1]

# copy_data = data.copy()

# copy_data.reverse()

# if data == copy_data:
#     print("Palindrome")
# else:
#     print("Not Palindrome")



# # Tuples

# # Tuples are immutable collections of values.

# numbers = (10, 20, 30, 40)

# print(numbers)

# print(numbers[0])


# # Practice Question 1

# subjects = ("Python", "Java", "C++")

# print(subjects)


# # Practice Question 2

# marks = (90, 80, 70)

# print(marks[1])



# # Tuple Methods

# # Tuple methods are used to perform operations on tuples.

# numbers = (1, 2, 3, 2, 2)

# print(numbers.count(2))

# print(numbers.index(3))


# # Practice Question 1

# grades = ("A", "B", "A", "C", "A")

# print(grades.count("A"))


# # Practice Question 2

# data = (10, 20, 30, 40)

# print(data.index(30))



# # Practice Question - Count Grade A

# grades = ("C", "D", "A", "A", "B", "B", "A")

# print(grades.count("A"))



# # Practice Question - Sort Grades

# grades = ["C", "D", "A", "A", "B", "B", "A"]

# grades.sort()

# print(grades)



# # LECTURE 4 - DICTIONARIES AND SETS


# # Dictionaries

# # Dictionaries store data in key-value pairs.

# student = {
#     "name": "Ankit",
#     "marks": 95,
#     "city": "Dharan"
# }

# print(student)

# print(student["name"])


# # Practice Question 1

# car = {
#     "brand": "Toyota",
#     "model": "Corolla"
# }

# print(car)


# # Practice Question 2

# employee = {
#     "name": "Rahul",
#     "salary": 50000
# }

# print(employee["salary"])



# # Nested Dictionaries

# # A dictionary can contain another dictionary inside it.

# student = {
#     "name": "Ankit",
#     "scores": {
#         "Math": 95,
#         "Science": 90
#     }
# }

# print(student["scores"]["Math"])


# # Practice Question 1

# company = {
#     "employee": {
#         "name": "Rahul",
#         "salary": 50000
#     }
# }

# print(company["employee"]["name"])


# # Practice Question 2

# school = {
#     "student": {
#         "name": "Aman",
#         "grade": "A"
#     }
# }

# print(school["student"]["grade"])



# # Dictionary Methods

# # Dictionary methods help access and update data.

# student = {
#     "name": "Ankit",
#     "marks": 95
# }

# print(student.keys())

# print(student.values())

# print(student.items())


# # Practice Question 1

# data = {
#     "city": "Dharan",
#     "country": "Nepal"
# }

# print(data.keys())


# # Practice Question 2

# info = {
#     "course": "Python",
#     "duration": 6
# }

# print(info.values())



# # get() Method

# # get() safely retrieves a value from a dictionary.

# student = {
#     "name": "Ankit"
# }

# print(student.get("name"))

# print(student.get("age"))


# # Practice Question 1

# car = {
#     "brand": "Toyota"
# }

# print(car.get("brand"))


# # Practice Question 2

# employee = {
#     "name": "Rahul"
# }

# print(employee.get("salary"))



# # update() Method

# # update() adds or updates key-value pairs.

# student = {
#     "name": "Ankit"
# }

# student.update({"marks": 95})

# print(student)


# # Practice Question 1

# data = {
#     "city": "Dharan"
# }

# data.update({"country": "Nepal"})

# print(data)


# # Practice Question 2

# info = {
#     "course": "Python"
# }

# info.update({"duration": 6})

# print(info)



# # Practice Question - Student Marks Dictionary

# marks = {}

# marks["Math"] = 90
# marks["Science"] = 85
# marks["English"] = 95

# print(marks)



# # Sets

# # Sets store unique values and do not allow duplicates.

# numbers = {1, 2, 3, 2, 1}

# print(numbers)


# # Practice Question 1

# languages = {"Python", "Java", "Python"}

# print(languages)


# # Practice Question 2

# values = {10, 20, 30}

# print(values)



# # Creating Empty Set

# # Empty sets are created using set().

# empty_set = set()

# print(type(empty_set))


# # Practice Question 1

# data = set()

# data.add(10)

# print(data)


# # Practice Question 2

# numbers = set()

# numbers.add(100)

# print(numbers)



# # Set Methods

# # Set methods are used to modify sets.

# numbers = {1, 2, 3}

# numbers.add(4)

# print(numbers)

# numbers.remove(2)

# print(numbers)


# # Practice Question 1

# colors = {"Red", "Blue"}

# colors.add("Green")

# print(colors)


# # Practice Question 2

# subjects = {"Python", "Java", "C++"}

# subjects.remove("Java")

# print(subjects)



# # Union Method

# # union() combines all unique values from sets.

# set1 = {1, 2, 3}
# set2 = {3, 4, 5}

# print(set1.union(set2))


# # Practice Question 1

# a = {"Python", "Java"}
# b = {"C++", "Java"}

# print(a.union(b))


# # Practice Question 2

# x = {10, 20}
# y = {20, 30}

# print(x.union(y))



# # Intersection Method

# # intersection() returns common values from sets.

# set1 = {1, 2, 3}
# set2 = {2, 3, 4}

# print(set1.intersection(set2))


# # Practice Question 1

# a = {"Python", "Java"}
# b = {"Java", "C++"}

# print(a.intersection(b))


# # Practice Question 2

# x = {10, 20, 30}
# y = {20, 40}

# print(x.intersection(y))



# # Practice Question - Classroom Count

# subjects = {
#     "Python",
#     "Java",
#     "C++",
#     "Python",
#     "Java",
#     "C",
#     "JavaScript"
# }

# print(len(subjects))



# # Practice Question - Store 9 and 9.0 Separately

# values = {
#     ("int", 9),
#     ("float", 9.0)
# }

# print(values)
