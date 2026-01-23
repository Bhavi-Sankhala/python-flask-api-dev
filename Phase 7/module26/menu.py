import requests

BASE_URL = "http://127.0.0.1:5000"

def add_student():
    name = input("Enter name: ")
    roll_no = input("Enter roll number: ")
    class_name = input("Enter class: ")
    res = requests.post(f"{BASE_URL}/students", json={
        "name": name,
        "roll_no": roll_no,
        "class": class_name
    })
    print(res.json())

def add_marks():
    roll_no = input("Enter roll number: ")
    subject = input("Enter subject: ")
    marks = int(input("Enter marks: "))
    res = requests.post(f"{BASE_URL}/marks", json={
        "roll_no": roll_no,
        "subject": subject,
        "marks": marks
    })
    print(res.json())

def view_marksheet():
    roll_no = input("Enter roll number: ")
    res = requests.get(f"{BASE_URL}/marksheet/{roll_no}")
    data = res.json()
    if "error" in data:
        print(data["error"])
    else:
        print(f"\nMarksheet for {data['name']} (Class {data['class']})")
        print("-"*30)
        for m in data["marks"]:
            print(f"{m['subject']}: {m['marks']}")
        print("-"*30)

def menu():
    while True:
        print("\n=== Marksheet Menu ===")
        print("1. Add Student")
        print("2. Add Marks")
        print("3. View Marksheet")
        print("0. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            add_marks()
        elif choice == "3":
            view_marksheet()
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
