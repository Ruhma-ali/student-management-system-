import sqlite3


# ---------------- CONNECT DATABASE ----------------

def connect_db():

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            father TEXT,
            email TEXT,
            phone TEXT,
            course TEXT
        )
    """)

    conn.commit()
    conn.close()


# ---------------- ADD STUDENT ----------------

def add_student(name, father, email, phone, course):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name,father,email,phone,course) VALUES(?,?,?,?,?)",
        (name, father, email, phone, course)
    )

    conn.commit()
    conn.close()


# ---------------- GET STUDENTS ----------------

def get_students():

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    rows = cur.fetchall()

    conn.close()

    return rows


# ---------------- UPDATE STUDENT ----------------

def update_student(id, name, father, email, phone, course):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
        UPDATE students
        SET
            name=?,
            father=?,
            email=?,
            phone=?,
            course=?
        WHERE id=?
    """, (name, father, email, phone, course, id))

    conn.commit()
    conn.close()


# ---------------- DELETE STUDENT ----------------

def delete_student(id):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()


# ---------------- SEARCH STUDENT ----------------

def search_student(keyword):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM students
        WHERE
            name LIKE ?
            OR father LIKE ?
            OR email LIKE ?
            OR phone LIKE ?
            OR course LIKE ?
    """, (
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    rows = cur.fetchall()

    conn.close()

    return rows