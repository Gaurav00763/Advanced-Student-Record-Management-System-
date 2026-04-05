import json
import os
import matplotlib.pyplot as plt

FILE_NAME = "students.json"
USERNAME = "admin"
PASSWORD = "1234"

# -------- FILE HANDLING --------
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

students = load_students()

# -------- UTIL FUNCTIONS --------
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to continue...")

def calculate_grade(marks):
    if marks >= 90: return "A+"
    elif marks >= 80: return "A"
    elif marks >= 70: return "B"
    elif marks >= 60: return "C"
    elif marks >= 50: return "D"
    else: return "F"

def calculate_result(marks):
    return "Pass" if marks >= 40 else "Fail"

def find_student(roll):
    for s in students:
        if s["roll"] == roll:
            return s
    return None

# -------- LOGIN --------
def login():
    clear()
    print("="*50)
    print("STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*50)
    print("Login Required\n")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin successful!")
        pause()
        return True
    else:
        print("\nInvalid login!")
        pause()
        return False

# -------- ADD --------
def add_student():
    clear()
    print("=== ADD STUDENT ===")

    roll = input("Enter Roll No: ")

    if find_student(roll):
        print("⚠️ Roll already exists!")
        pause()
        return

    name = input("Enter Name: ")
    course = input("Enter Course: ")
    sem = input("Enter Semester: ")

    try:
        marks = float(input("Enter Marks: "))
    except:
        print("Invalid marks!")
        pause()
        return

    grade = calculate_grade(marks)
    result = calculate_result(marks)

    students.append({
        "roll": roll,
        "name": name,
        "course": course,
        "sem": sem,
        "marks": marks,
        "grade": grade,
        "result": result
    })

    save_students(students)
    print("✅ Student added!")
    pause()

# -------- DISPLAY --------
def display():
    clear()
    print("=== STUDENT RECORDS ===\n")

    if not students:
        print("No data found.")
        pause()
        return

    print(f"{'Roll':<10}{'Name':<15}{'Course':<12}{'Sem':<6}{'Marks':<8}{'Grade':<6}{'Result':<6}")
    print("-"*65)

    for s in students:
        print(f"{s['roll']:<10}{s['name']:<15}{s['course']:<12}{s['sem']:<6}{s['marks']:<8}{s['grade']:<6}{s['result']:<6}")

    pause()

# -------- SEARCH --------
def search():
    clear()
    roll = input("Enter Roll No: ")
    s = find_student(roll)

    if s:
        print("\nStudent Found:")
        for k,v in s.items():
            print(f"{k}: {v}")
    else:
        print("Not found!")

    pause()

# -------- UPDATE --------
def update():
    clear()
    roll = input("Enter Roll No: ")
    s = find_student(roll)

    if not s:
        print("Not found!")
        pause()
        return

    s["name"] = input("New Name: ")
    s["course"] = input("New Course: ")
    s["sem"] = input("New Sem: ")
    s["marks"] = float(input("New Marks: "))

    s["grade"] = calculate_grade(s["marks"])
    s["result"] = calculate_result(s["marks"])

    save_students(students)
    print("Updated!")
    pause()

# -------- DELETE --------
def delete():
    clear()
    roll = input("Enter Roll No: ")
    s = find_student(roll)

    if s:
        students.remove(s)
        save_students(students)
        print("Deleted!")
    else:
        print("Not found!")

    pause()

# -------- REPORT --------
def report():
    clear()
    roll = input("Enter Roll No: ")
    s = find_student(roll)

    if not s:
        print("Not found!")
        pause()
        return

    print("\n=== REPORT CARD ===")
    for k,v in s.items():
        print(f"{k}: {v}")

    pause()

# -------- STATS --------
def stats():
    clear()

    if not students:
        print("No data!")
        pause()
        return

    total = len(students)
    avg = sum(s["marks"] for s in students)/total
    high = max(students, key=lambda x:x["marks"])
    low = min(students, key=lambda x:x["marks"])

    print(f"Total Students: {total}")
    print(f"Average Marks: {avg:.2f}")
    print(f"Highest: {high['name']} ({high['marks']})")
    print(f"Lowest: {low['name']} ({low['marks']})")

    pause()

# -------- SORT --------
def sort_data():
    clear()
    print("1. Sort by Name")
    print("2. Sort by Marks")
    ch = input("Choice: ")

    if ch == '1':
        data = sorted(students, key=lambda x:x["name"])
    elif ch == '2':
        data = sorted(students, key=lambda x:x["marks"], reverse=True)
    else:
        return

    for s in data:
        print(s)

    pause()

# -------- GRAPH --------
def show_graph():
    clear()

    if not students:
        print("No data available!")
        pause()
        return

    names = [s["name"] for s in students]
    marks = [s["marks"] for s in students]

    plt.figure()
    plt.bar(names, marks)

    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.title("Student Performance Graph")

    plt.show()

# -------- MAIN --------
def main():
    if not login():
        return

    while True:
        clear()
        print("===== MENU =====")
        print("1. Add")
        print("2. Display")
        print("3. Search")
        print("4. Update")
        print("5. Delete")
        print("6. Report Card")
        print("7. Statistics")
        print("8. Sort")
        print("9. Show Graph")
        print("10. Exit")

        ch = input("Enter choice: ")

        if ch == '1': add_student()
        elif ch == '2': display()
        elif ch == '3': search()
        elif ch == '4': update()
        elif ch == '5': delete()
        elif ch == '6': report()
        elif ch == '7': stats()
        elif ch == '8': sort_data()
        elif ch == '9': show_graph()
        elif ch == '10': break
        else: print("Invalid!")

# RUN
main()