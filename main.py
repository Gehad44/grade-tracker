grades = {}

def add_course():
    name = input("Course name: ")
    try:
        grade = float(input("Grade: "))
    except ValueError:
        print("Please enter a number.")
        return
    grades[name] = grade
    print("Added!")

def show_grades():
    if not grades:
        print("No courses yet.")
        return
    for name, grade in grades.items():
        print(f"{name}: {grade}")

def show_average():
    if not grades:
        print("No courses yet.")
        return
    average = sum(grades.values()) / len(grades)
    print(f"Average: {average:.2f}")

while True:
    print("\n1. Add course")
    print("2. Show grades")
    print("3. Average")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_course()
    elif choice == "2":
        show_grades()
    elif choice == "3":
        show_average()
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
