from .models import get_connection

def add_student(name, roll):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO students(name, roll) VALUES (?, ?)", (name, roll))
    conn.commit()
    conn.close()

def get_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    conn.close()
    return data
