"""Practice examples for Python variables.

Run this file with:
    python variables.py
"""


def main():
    # 1. Creating variables
    student_name = "Nikhil Patel"
    student_age = 21
    city = "Maihar"

    print("Student details:")
    print("Name:", student_name)
    print("Age:", student_age)
    print("City:", city)

    # 2. Assigning and reassigning values
    student_age = 22
    print("\nUpdated age:", student_age)

    # 3. Using variables in calculations
    first_number = 10
    second_number = 20

    print("\nCalculations:")
    print("Sum:", first_number + second_number)
    print("Difference:", second_number - first_number)
    print("Product:", first_number * second_number)
    print("Division:", second_number / first_number)

    # 4. Multiple assignment
    student_name, student_age, city = "Nikhil Patel", 21, "Maihar"
    print("\nMultiple assignment:", student_name, student_age, city)

    # 5. Assigning the same value to multiple names
    first_score = second_score = third_score = 100
    print("Scores:", first_score, second_score, third_score)

    # 6. Unpacking values
    marks = (80, 90, 95)
    math_marks, science_marks, english_marks = marks
    print("Subject marks:", math_marks, science_marks, english_marks)

    # 7. Swapping variables
    first_value = 50
    second_value = 100
    print("\nBefore swapping:", first_value, second_value)

    first_value, second_value = second_value, first_value
    print("After swapping:", first_value, second_value)

    # 8. Printing text and variables together
    print(f"\nMy name is {student_name} and I live in {city}.")

    # 9. Checking the type of values
    print("\nTypes:")
    print(type(student_name))
    print(type(student_age))
    print(type(5.5))
    print(type(True))

    # 10. Dynamic typing: a name can refer to objects of different types
    value = 10
    print("\nDynamic typing:", value, type(value))

    value = "Python"
    print("Dynamic typing:", value, type(value))

    value = 5.5
    print("Dynamic typing:", value, type(value))

    # 11. Multiple names referring to the same object
    first_number = 100
    second_number = first_number
    print("\nSame object identity:", first_number is second_number)
    print("First identity:", id(first_number))
    print("Second identity:", id(second_number))

    # 12. Reassignment changes one name binding, not the other
    first_number = 10
    second_number = first_number
    first_number = 20
    print("\nAfter reassignment:", first_number, second_number)

    # 13. Constants by convention (uppercase names)
    PI = 3.14159
    MAX_ATTEMPTS = 3
    print("\nConvention-based constants:", PI, MAX_ATTEMPTS)

    # 14. Deleting a name
    temporary_value = 50
    print("\nBefore deleting:", temporary_value)
    del temporary_value
    # print(temporary_value)  # Uncomment to see NameError

    # 15. Variable and function names
    def greet_student():
        print("Hello", student_name)

    print("\nFunction example:")
    greet_student()

    # 16. Local and module-level (global) names
    college_name = "AKS University"

    def show_college():
        local_message = "I am learning Python."
        print(local_message)
        print(college_name)

    print("\nScope example:")
    show_college()


if __name__ == "__main__":
    main()
