import sqlite3
import re
from datetime import datetime, date

conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL,
    dob TEXT NOT NULL,
    added_on TEXT NOT NULL
)
""")
conn.commit()

def validate_email(email_str):
    pattern = r"\b[\w._%+-]+@[\w.-]+\.[a-zA-Z]{2,}\b"
    return re.fullmatch(pattern, email_str)

def validate_phone(phone_str):
    pattern = r"\d{3}-\d{3}-\d{4}"  # match 123-456-7890
    return re.fullmatch(pattern, phone_str)

def calc_age(dob_str):
    dob = datetime.strptime(dob_str, "%Y-%m-%d").date()  # convert string to date
    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age

def add_contact(name, email, phone, dob):
    if not validate_email(email):
        print("Invalid email format.")
        return
    if not validate_phone(phone):
        print("Invalid phone format.")
        return
    added_on = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO contacts (name, email, phone, dob, added_on) VALUES (?, ?, ?, ?, ?)",
        (name, email, phone, dob, added_on)
    )
    conn.commit()
    print(f"Contact '{name}' added successfully!")

def view_contacts():
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    for row in rows:
        age = calc_age(row[4])
        print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Phone: {row[3]}, DOB: {row[4]} (Age: {age}), Added on: {row[5]}")

def search_contacts(keyword):
    cursor.execute(
        "SELECT * FROM contacts WHERE name LIKE ? OR email LIKE ? OR phone LIKE ?",
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
    )
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            age = calc_age(row[4])
            print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Phone: {row[3]}, DOB: {row[4]} (Age: {age}), Added on: {row[5]}")
    else:
        print("No contacts found.")

def update_contact(contact_id, field, new_value):
    if field == "email" and not validate_email(new_value):
        print("Invalid email format.")
        return
    if field == "phone" and not validate_phone(new_value):
        print("Invalid phone format.")
        return
    cursor.execute(f"UPDATE contacts SET {field} = ? WHERE id = ?", (new_value, contact_id))
    conn.commit()
    print("Contact updated successfully!")

def delete_contact(contact_id):
    cursor.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    conn.commit()
    print("Contact deleted successfully!")

def birthdays_today():
    today = date.today().strftime("%m-%d")
    cursor.execute("SELECT name, dob FROM contacts")
    rows = cursor.fetchall()
    for row in rows:
        if row[1][5:] == today:  # compare MM-DD
            print(f"Today is {row[0]}'s birthday!")

def export_contacts(filename="contacts.txt"):
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    with open(filename, "w") as f:
        for row in rows:
            age = calc_age(row[4])
            f.write(f"Name: {row[1]}, Email: {row[2]}, Phone: {row[3]}, DOB: {row[4]} (Age: {age}), Added on: {row[5]}\n")
    print(f"Contacts exported to {filename}")

if __name__ == "__main__":
    add_contact("Alice Smith", "alice.smith@example.com", "123-456-7890", "1990-05-21")
    add_contact("Bob Johnson", "bob_johnson@company.co.in", "987-654-3210", "1985-11-30")

    print("\nAll Contacts:")
    view_contacts()

    print("\nSearch for 'Alice':")
    search_contacts("Alice")

    print("\nUpdate Bob's phone:")
    update_contact(2, "phone", "555-555-5555")

    print("\nContacts after update:")
    view_contacts()

    print("\nBirthdays today:")
    birthdays_today()

    print("\nExporting contacts:")
    export_contacts()
