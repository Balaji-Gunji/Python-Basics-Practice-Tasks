

# Task 1: Syntax Errors (Corrected Programs)
print("Hello World")

a = 10
b = 20
print("Sum =", a + b)


for i in range(5):
    print(i)


if 10 > 5:
    print("10 is greater")

def greet():
    print("Welcome to Python")

greet()

# Task 2
name = "Gunji Balaji"
age = 22
city = "Addanki"

print("Name :", name)
print("Age :", age)
print("City :", city)

# Task 3
marks = 80

if marks >= 35:
    print("Pass")
else:
    print("Fail")

# 2. INDENTATION

# Task 1
age = 22

if age >= 18:
    print("Adult")

# Task 2
for i in range(1, 6):
    print(i)

# Task 3
for i in range(3):
    print("Python")

# 3. COMMENTS
# This variable stores student name
student = "Balaji"

# This prints the student name
print(student)

"""
This is a multi-line comment.

Python supports multi-line comments
using triple quotes.
"""

def addition(a, b):
    """
    This function returns the addition
    of two numbers.
    """
    return a + b

print("Addition =", addition(10, 20))

# 4. CASE SENSITIVITY
name = "Python"
Name = "Programming"
NAME = "Language"

print(name)
print(Name)
print(NAME)
print("name, Name and NAME are three different variables.")

# 5. VARIABLES
# Task 1
name = "Balaji"
age = 22
salary = 25000
print(name)
print(age)
print(salary)

# Task 2
print("\nSwap Variables")

a = 10
b = 20

print("Before Swap:", a, b)

a, b = b, a

print("After Swap:", a, b)

# Task 3
x = y = z = 100
print(x)
print(y)
print(z)

p, q, r = 1, 2, 3
print(p, q, r)

# Task 4
print("\n10 Valid Variable Names")

print("""
student
student1
student_name
Student
marks
_marks
totalMarks
age2
salary
cityName
""")

print("10 Invalid Variable Names")

print("""
1student -> Starts with number
first-name -> Hyphen not allowed
my name -> Space not allowed
class -> Keyword
for -> Keyword
@marks -> Special character
salary$ -> Special character
total% -> Special character
my.name -> Dot not allowed
#value -> Special character
""")

# 6. IDENTIFIERS
identifiers = ["student1", "1student", "first_name", "first-name"]

for item in identifiers:
    print(item, ":", item.isidentifier())

print("\nKeyword Check")
words = ["for", "if", "class", "total"]
for word in words:
    print(word, ":", keyword.iskeyword(word))


# 7. MIXED PRACTICE
# Program using variables, comments, indentation

student_name = "Balaji"
student_marks = 95

# Check pass or fail
if student_marks >= 35:
    print(student_name, "Passed")
else:
    print(student_name, "Failed")


mistakes = [
    "Missing colon (:)",
    "Wrong indentation",
    "Missing closing bracket",
    "Using keyword as variable",
    "Misspelled function name",
    "Wrong variable name",
    "Missing quotes for strings",
    "Assignment (=) instead of comparison (==)",
    "Incorrect capitalization",
    "Forgetting import statement"
]

for i, mistake in enumerate(mistakes, start=1):
    print(i, ".", mistake)

print("\nWhy Python is Case Sensitive?")

language = "Python"
Language = "Java"

print("language =", language)
print("Language =", Language)

print("""
Python treats uppercase and lowercase letters differently.

Example:
language != Language

Hence, Python is called a Case-Sensitive language.
""")

