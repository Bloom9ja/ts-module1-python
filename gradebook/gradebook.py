import csv
import sys
from statistics import mean, median

# students = [
#     {"name": "Ada", "course": "Python", "score": 91},
#     {"name": "Tolu", "course": "Python", "score": 78},
#     {"name": "Chi", "course": "Python", "score": 85},
#     {"name": "Bisi", "course": "Python", "score": "abc"},
#     {"name": "Emeka", "course": "Python", "score": 64}
# ]

# with open("gradebook/students.csv", "w", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames= ["name", "course", "score"])
#     writer.writeheader()
#     writer.writerows(students)

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit ("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        students = read_students(sys.argv[1])
    except FileNotFoundError:
        sys.exit("File does not exist")

    print_summary(students)

    if students:
        save_report(students)


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def read_students(filename):
    students = []

    with open(filename) as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["score"] = int(row["score"])
            except ValueError:
                print(f'Skipping {row["name"]}: score "{row["score"]}" is not a number')
                continue

            row["grade"] = letter(row["score"])
            students.append(row)

    return students


def print_summary(students):
    if not students:
        print("No valid student records found.")
        return

    scores = []

    for student in students:
        scores.append(student["score"])

    highest = max(students, key = lambda student: student["score"])
    lowest = min(students, key = lambda student: student["score"])

    print(f"Students: {len(students)}")
    print(f"Mean: {mean(scores)}")
    print(f"Median: {median(scores)}")
    print(f"Highest: {highest['name']} ({highest['score']})")
    print(f"Lowest: {lowest['name']} ({lowest['score']})")

def save_report(students):
    sorted_students = sorted(
        students,
        key = lambda student: student["score"],
        reverse = True
    )

    with open("gradebook/report.txt", "w") as file:
        for student in sorted_students:
            file.write(
                f"{student['name']},{student['score']},{student['grade']}\n"
            )

    print("Report saved to gradebook/report.txt")

if __name__ == "__main__":
    main()