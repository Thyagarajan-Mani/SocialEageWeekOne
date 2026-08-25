def findGrade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

# -- Main Program --

# Python
user_input = input("Enter the Mark (0-100): ")
try:
    value = int(user_input)
    print(f"You entered: {value}")
    if(value < 0 or value > 100):
        print("Mark must be between 0 and 100.")
    else:
        grade = findGrade(value)
        print(f"The grade for Mark {value} is: {grade}")
except ValueError:
    print("Invalid input. Please enter a valid integer.")