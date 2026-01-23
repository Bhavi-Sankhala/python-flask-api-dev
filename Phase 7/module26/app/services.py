from .models import get_connection

# Add a new student
def add_student(name, roll_no, class_name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, roll_no, class) VALUES (?, ?, ?)",
                   (name, roll_no, class_name))
    conn.commit()
    conn.close()
    return {"message": "Student added successfully."}

# Add marks for a student
def add_marks(roll_no, subject, marks):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM students WHERE roll_no = ?", (roll_no,))
    student = cursor.fetchone()
    if not student:
        return {"error": "Student not found."}
    student_id = student[0]
    cursor.execute("INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)",
                   (student_id, subject, marks))
    conn.commit()
    conn.close()
    return {"message": "Marks added successfully."}

# Get a student’s marksheet
def get_marksheet(roll_no):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, class FROM students WHERE roll_no = ?", (roll_no,))
    student = cursor.fetchone()
    if not student:
        return {"error": "Student not found."}

    student_id, name, class_name = student
    cursor.execute("SELECT subject, marks FROM marks WHERE student_id = ?", (student_id,))
    marks = cursor.fetchall()
    conn.close()

    return {
        "roll_no": roll_no,
        "name": name,
        "class": class_name,
        "marks": [{"subject": sub, "marks": m} for sub, m in marks]
    }
