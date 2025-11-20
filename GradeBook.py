# GradeBook.py
# Project: GradeBook Analyzer CLI
# Author: Vaibhav Kumar
# presented by:vivek kumar
# Roll No.: 2501730438
# Date: 19-11-2025
# College: K.R. Mangalam University,gurugram,haryana
# Course: Programming for Problem Solving Using Python (ETCCPP102)
# Faculty: Ms. Neha Kaushik




import csv

# -------------------------------------------------
# Function to calculate average manually
# -------------------------------------------------
def calculate_average(marks_dict):
    total = sum(marks_dict.values())
    count = len(marks_dict)
    return total / count if count > 0 else 0




# -------------------------------------------------
# Function to calculate median manually
# -------------------------------------------------
def calculate_median(marks_dict):
    values = sorted(marks_dict.values())
    n = len(values)
    if n == 0:
        return 0
    mid = n // 2
    if n % 2 == 0:
        return (values[mid - 1] + values[mid]) / 2
    else:
        return values[mid]

# -------------------------------------------------
# Function to find maximum marks manually
# ------------------------------------------------
def find_max_score(marks_dict):
    if not marks_dict:
        return 0
    max_val = list(marks_dict.values())[0]
    for val in marks_dict.values():
        if val > max_val:
            max_val = val
    return max_val



# -------------------------------------------------
# Function to find minimum marks manually
# -------------------------------------------------
def find_min_score(marks_dict):
    if not marks_dict:
        return 0
    min_val = list(marks_dict.values())[0]
    for val in marks_dict.values():
        if val < min_val:
            min_val = val
    return min_val

# -------------------------------------------------
# Function to assign letter grades
# -------------------------------------------------
def assign_grades(marks_dict):
    grades = {}
    for name, mark in marks_dict.items():
        if mark >= 90:
            grades[name] = "A"
        elif mark >= 80:
            grades[name] = "B"
        elif mark >= 70:
            grades[name] = "C"
        elif mark >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

# -------------------------------------------------
# Function to count total students per grade
# -------------------------------------------------
def grade_distribution(grades):
    dist = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades.values():
        if g in dist:
            dist[g] += 1
    return dist

# -------------------------------------------------
# Function for manual data input
# -------------------------------------------------
def input_marks():
    marks = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        mark = float(input(f"Enter marks for {name}: "))
        marks[name] = mark
    return marks

# -------------------------------------------------
# Function to load data from a CSV file
# -------------------------------------------------
def load_from_csv(filename):
    marks = {}
    try:
        with open(filename, newline='') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                name, mark = row
                marks[name] = float(mark)
        print("CSV file loaded successfully.")
    except Exception as e:
        print("Error loading CSV:", e)
    return marks

# -------------------------------------------------
# Function to print formatted summary table
# -------------------------------------------------
def print_summary(marks, grades):
    print("\nName\t\tMarks\tGrade")
    print("---------------------------------")
    for name in marks:
        print(f"{name:<12}\t{marks[name]:<7}\t{grades[name]}")
    print("---------------------------------")
    print(f"Average: {calculate_average(marks):.2f}")
    print(f"Median: {calculate_median(marks):.2f}")
    print(f"Highest: {find_max_score(marks)}")
    print(f"Lowest: {find_min_score(marks)}")

# -------------------------------------------------
# Function to export grade table to CSV
# -------------------------------------------------
def export_to_csv(marks, grades):
    filename = "grades_report.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])
        for name in marks:
            writer.writerow([name, marks[name], grades[name]])
    print(f"Grades exported successfully to {filename}")

# -------------------------------------------------
# Main function: menu-based CLI loop
# -------------------------------------------------
def main():
    print("===================================")
    print("       GradeBook Analyzer CLI      ")
    print("===================================")

    while True:
        print("\nMenu:")
        print("1. Manual Input")
        print("2. Import from CSV")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            marks = input_marks()
        elif choice == "2":
            filename = input("Enter CSV file name (e.g., marks.csv): ")
            marks = load_from_csv(filename)
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")
            continue

        if not marks:
            print("No data found.")
            continue

        grades = assign_grades(marks)
        print_summary(marks, grades)

        passed_students = [n for n, m in marks.items() if m >= 40]
        failed_students = [n for n, m in marks.items() if m < 40]

        print("\nPassed Students:", passed_students)
        print("Failed Students:", failed_students)

        dist = grade_distribution(grades)
        print("\nGrade Distribution:", dist)

        export = input("\nDo you want to export grade report to CSV? (yes/no): ").lower()
        if export == "yes":
            export_to_csv(marks, grades)

        again = input("\nRun analysis again? (yes/no): ").lower()
        if again != "yes":
            print("Thank you for using GradeBook Analyzer!")
            break

# -------------------------------------------------
# Run the main program
# -------------------------------------------------
if __name__ == "__main__":
    main()
