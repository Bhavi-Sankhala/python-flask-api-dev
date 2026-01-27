import requests

BASE_URL = "http://127.0.0.1:5000"

while True:
    print("\n1. Add Student\n2. View Students\n0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        roll = input("Roll: ")
        requests.post(f"{BASE_URL}/students", json={"name": name, "roll": roll})
        print("Student added!")

    elif choice == "2":
        res = requests.get(f"{BASE_URL}/students")
        print(res.json())

    elif choice == "0":
        break
