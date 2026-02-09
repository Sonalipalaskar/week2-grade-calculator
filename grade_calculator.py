# Student Grade Calculator


def find_grade(avg_marks):
    """Return grade and feedback based on average marks"""
    if avg_marks >= 90:
        return "A", "Outstanding performance!"
    elif avg_marks >= 80:
        return "B", "Great job! Keep improving."
    elif avg_marks >= 70:
        return "C", "Good effort. You can do better."
    elif avg_marks >= 60:
        return "D", "Needs more practice."
    else:
        return "F", "Performance below expectations."

def read_valid_input(message, low=0, high=100):
    """Read numeric input safely within a range"""
    while True:
        try:
            num = float(input(message))
            if low <= num <= high:
                return num
            print(f"Enter value between {low} and {high}")
        except ValueError:
            print("Invalid input! Numbers only.")

def run_grade_calculator():
    print("=" * 50)
    print("        STUDENT GRADE CALCULATOR")
    print("=" * 50)

    # Number of students
    while True:
        try:
            total_students = int(input("How many students? "))
            if total_students > 0:
                break
            print("Number must be greater than zero.")
        except ValueError:
            print("Please enter a valid integer.")

    names = []
    marks_data = []
    results = []

    # Input section
    for count in range(1, total_students + 1):
        print(f"\n--- Student {count} ---")

        student_name = input("Enter name: ").strip()
        while not student_name:
            student_name = input("Name cannot be empty. Enter again: ").strip()
        names.append(student_name)

        print("Enter marks:")
        m1 = read_valid_input("Math: ")
        m2 = read_valid_input("Science: ")
        m3 = read_valid_input("English: ")

        marks_data.append([m1, m2, m3])

        avg = (m1 + m2 + m3) / 3
        grade, feedback = find_grade(avg)

        results.append({
            "avg": avg,
            "grade": grade,
            "feedback": feedback
        })

    # Output section
    print("\n" + "=" * 55)
    print("               RESULT SUMMARY")
    print("=" * 55)
    print(f"{'Name':<18} {'Average':>8} {'Grade':>8}  Comment")
    print("-" * 55)

    for i in range(total_students):
        print(f"{names[i]:<18} {results[i]['avg']:>8.1f} {results[i]['grade']:>8}  {results[i]['feedback']}")

    # Statistics
    averages = [r["avg"] for r in results]
    print("\n" + "=" * 55)
    print("              CLASS STATISTICS")
    print("=" * 55)
    print(f"Students Count : {total_students}")
    print(f"Class Average  : {sum(averages)/len(averages):.1f}")
    print(f"Highest Score  : {max(averages):.1f} ({names[averages.index(max(averages))]})")
    print(f"Lowest Score   : {min(averages):.1f} ({names[averages.index(min(averages))]})")

    print("\nThank you for using the system!")

if __name__ == "__main__":
    run_grade_calculator()
