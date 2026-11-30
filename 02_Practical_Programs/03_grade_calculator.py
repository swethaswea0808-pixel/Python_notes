try:
    mark = float(input("Enter mark (0-100): "))
    if not 0 <= mark <= 100:
        print("Mark must be between 0 and 100.")
    elif mark >= 90:
        print("Grade: A")
    elif mark >= 75:
        print("Grade: B")
    elif mark >= 50:
        print("Grade: C")
    else:
        print("Needs improvement")
except ValueError:
    print("Enter a valid number.")
