'''Data Types
Integer - whole numbers, including negative numbers and zero
Float - decimal values, example - 56.57, 0.01, 5.78
Boolean - True and False
Complex - a + bj
String - text, sentence, characters (everything in quotes is treated as string)

1. Integer'''
int_var = 52
print(int_var)

type(int_var)

id(int_var)

temp = 34.52
print(temp)
print(type(temp))
print(id(temp))

is_male = True
print(is_male)

type(is_male)

id(is_male)
x = 3 + 4j
y = 5 - 2J
print(x)
print(y)
print(type(x))
print(type(y))

# Text and collection examples
student_name = "Nikhil Patel"
marks = [80, 90, 95]
coordinates = (10, 20)
number_range = range(1, 10)
student = {"name": student_name, "marks": marks}
unique_numbers = {1, 2, 2, 3}
fixed_set = frozenset([1, 2, 3])
missing_value = None

for value in (student_name, marks, coordinates, number_range, student,
              unique_numbers, fixed_set, missing_value):
    print(value, type(value))
