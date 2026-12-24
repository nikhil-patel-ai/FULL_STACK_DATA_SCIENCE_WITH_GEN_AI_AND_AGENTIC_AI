# Python Variables

## Learning Objectives

By the end of this topic, you should be able to create and reassign variables, follow naming rules, use values in expressions, unpack and swap values, and explain basic object references and scope.

## 1. What Is a Variable?

A **variable** is a name that refers to an object (a value) so a program can use it later.

```python
student_name = "Nikhil Patel"
student_age = 21
city = "Maihar"

print(student_name)
print(student_age)
print(city)
```

Output:

```text
Nikhil Patel
21
Maihar
```

Think of a variable as a label connected to a value:

```text
student_age ───► 21
```

Python manages objects and memory automatically. A variable is not a permanently fixed box.

## 2. Assignment and Reassignment

Syntax: `variable_name = value`

The `=` operator assigns the result on the right to the name on the left.

```python
first_number = 10
second_number = 5
total = first_number + second_number
print(total)  # 15

age = 21
age = 22
print(age)  # 22
```

Reassignment changes what the name refers to; it does not modify an immutable integer object in place.

## 3. Dynamic Typing

Python is dynamically typed: you do not declare a variable's type in advance. The type belongs to the object currently referenced by the name.

```python
value = 10
print(value, type(value))

value = "Python"
print(value, type(value))

value = 5.5
print(value, type(value))
```

Output:

```text
10 <class 'int'>
Python <class 'str'>
5.5 <class 'float'>
```

Detailed study of `int`, `float`, `str`, and `bool` belongs to the Data Types topic.

## 4. Variable Naming Rules

Python identifiers:
1. May contain letters, digits, and underscores.
2. Cannot begin with a digit.
3. Cannot contain spaces or hyphens.
4. Are case-sensitive: `name`, `Name`, and `NAME` are different.
5. Cannot be Python keywords such as `class`, `if`, or `for`.
6. May begin with an underscore.

Valid:

```python
student_name = "Nikhil Patel"
student2 = "Aarav"
_marks = 90
total_marks = 450
```

Invalid examples are comments so this code remains executable:

```python
# 2student = "Nikhil"  # Cannot start with a digit
# student-name = "Nikhil"  # Hyphen is not allowed
# student name = "Nikhil"  # Spaces are not allowed
# class = "Python"  # 'class' is a keyword
```

## 5. Meaningful Names and snake_case

Choose names that explain the purpose of the value. Python commonly uses **snake_case** for variables and functions.

```python
# Less descriptive
x = 450

# More descriptive
total_marks = 450
student_name = "Nikhil Patel"
date_of_birth = "2005-01-01"
```

## 6. Printing Variables and Using Expressions

Use `print()` to display values. Variables can also be used in calculations.

```python
student_name = "Nikhil Patel"
student_age = 21
price = 60
quantity = 3
total_price = price * quantity

print("Name:", student_name)
print("Age:", student_age)
print("Total price:", total_price)
```

Output:

```text
Name: Nikhil Patel
Age: 21
Total price: 180
```

## 7. Multiple Assignment

Assign different values to multiple names in one statement:

```python
student_name, age, city = "Nikhil Patel", 21, "Maihar"
print(student_name, age, city)
```

The number of target names must match the number of supplied values.

## 8. Assigning One Value to Multiple Names

```python
first_score = second_score = third_score = 100
print(first_score, second_score, third_score)
```

All names refer to the same object. Be careful with mutable objects such as lists: changing the shared list through one name is visible through the others.

## 9. Unpacking Values

Unpacking assigns items from an iterable to multiple names.

```python
marks = (80, 90, 95)
math_marks, science_marks, english_marks = marks
print(math_marks, science_marks, english_marks)
```

## 10. Swapping Variables

Python supports swapping without a temporary variable:

```python
first_value = 50
second_value = 100

first_value, second_value = second_value, first_value

print(first_value)   # 100
print(second_value)  # 50
```

## 11. Checking Type and Object Identity

`type()` returns the type of the referenced object.

```python
student_name = "Nikhil Patel"
student_age = 21
print(type(student_name))
print(type(student_age))
```

Multiple names can refer to the same object:

```python
first_number = 100
second_number = first_number

print(first_number is second_number)
print(id(first_number))
print(id(second_number))
```

`id()` returns an object's identity. Its numeric result is implementation-dependent; do not treat it as a portable memory address.

## 12. Reassignment and References

```python
first_number = 10
second_number = first_number
first_number = 20

print(first_number)   # 20
print(second_number)  # 10
```

Rebinding `first_number` does not rebind `second_number`. This example uses integers, which are immutable.

## 13. Deleting a Name

The `del` statement removes a name binding. It does not promise that the object is immediately removed from memory; Python manages object lifetime.

```python
temporary_value = 50
print(temporary_value)
del temporary_value
# print(temporary_value)  # Uncomment to see NameError
```

## 14. Constants by Convention

Python does not enforce ordinary variables as constants. By convention, names intended not to be reassigned are written in uppercase.

```python
PI = 3.14159
MAX_ATTEMPTS = 3
COLLEGE_NAME = "AKS University"
```

Uppercase communicates intent; it does not prevent reassignment.

## 15. Local and Global Scope (Introduction)

A name created inside a function is local to that function by default. A name defined at module level is global to that module.

```python
college_name = "AKS University"

def show_details():
    student_name = "Nikhil Patel"  # Local name
    print(student_name)
    print(college_name)  # Reads the module-level name

show_details()
```

Detailed scope rules, including `global` and `nonlocal`, are studied with Functions.

## 16. Variable Name vs Function Name

A variable name refers to an object. A function name refers to a function object, which can be called using parentheses.

```python
student_name = "Nikhil Patel"

def greet_student():
    print("Hello", student_name)

greet_student()
```

## 17. Common Mistakes

- Starting a name with a digit.
- Using spaces, hyphens, or reserved keywords in a name.
- Mixing uppercase and lowercase letters.
- Using a name before assigning it.
- Confusing assignment (`=`) with comparison (`==`).

```python
age = 21
is_adult = age >= 18
print(is_adult)  # True
```

## 18. Practice Tasks

Try these without looking at a solution:

1. Create variables for your name, age, city, and course. Print them with clear labels.
2. Store two numbers, then print their sum, difference, product, and quotient.
3. Swap two values and print them before and after swapping.
4. Unpack a tuple containing three subject marks into meaningful variable names.
5. Create a constant-by-convention named `PASS_MARKS` and use it in a comparison.

## Files in This Topic

- `README.md` — concept notes and examples.
- `variables.ipynb` — interactive explanations and experiments.
- `variables.py` — runnable Python practice script.
- `practice.ipynb` — independent exercises for variables, naming, assignment, unpacking and references.

## Quick Revision

- A variable is a name bound to an object.
- `=` assigns; `==` compares.
- Python uses dynamic typing.
- Use valid, meaningful `snake_case` names.
- Multiple assignment, unpacking, and swapping are supported.
- `type()` checks type; `id()` returns object identity.
- `del` removes a name binding, not necessarily the object immediately.
- Uppercase constant names are a convention, not enforced constants.
