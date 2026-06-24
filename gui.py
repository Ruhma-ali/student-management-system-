import tkinter as tk
from tkinter import ttk, messagebox

from database import *

# ---------------- CREATE DATABASE ----------------

connect_db()

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Student Management System")
root.geometry("900x650")
root.resizable(False, False)

# ---------------- VARIABLES ----------------

selected_id = ""

name_var = tk.StringVar()
father_var = tk.StringVar()
email_var = tk.StringVar()
phone_var = tk.StringVar()
course_var = tk.StringVar()
search_var = tk.StringVar()

# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 20, "bold")
)

title.pack(pady=15)

# ---------------- FORM FRAME ----------------

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

# Row 1

tk.Label(form_frame, text="Name", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=5, sticky="w")

tk.Entry(
    form_frame,
    textvariable=name_var,
    width=30
).grid(row=0, column=1, padx=10)

tk.Label(form_frame, text="Father Name", font=("Arial", 11)).grid(row=0, column=2, padx=10)

tk.Entry(
    form_frame,
    textvariable=father_var,
    width=30
).grid(row=0, column=3, padx=10)

# Row 2

tk.Label(form_frame, text="Email", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=5)

tk.Entry(
    form_frame,
    textvariable=email_var,
    width=30
).grid(row=1, column=1, padx=10)

tk.Label(form_frame, text="Phone", font=("Arial", 11)).grid(row=1, column=2, padx=10)

tk.Entry(
    form_frame,
    textvariable=phone_var,
    width=30
).grid(row=1, column=3, padx=10)

# Row 3

tk.Label(form_frame, text="Course", font=("Arial", 11)).grid(row=2, column=0, padx=10, pady=5)

tk.Entry(
    form_frame,
    textvariable=course_var,
    width=30
).grid(row=2, column=1, padx=10)

# ---------------- SEARCH FRAME ----------------

search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Search",
    font=("Arial", 11)
).pack(side=tk.LEFT, padx=5)

tk.Entry(
    search_frame,
    textvariable=search_var,
    width=35
).pack(side=tk.LEFT, padx=5)
# ---------------- TABLE FRAME ----------------

table_frame = tk.Frame(root)
table_frame.pack(pady=15)

scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)

tree = ttk.Treeview(
    table_frame,
    columns=("ID", "Name", "Father", "Email", "Phone", "Course"),
    show="headings",
    height=12,
    yscrollcommand=scroll_y.set
)

scroll_y.config(command=tree.yview)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Father", text="Father Name")
tree.heading("Email", text="Email")
tree.heading("Phone", text="Phone")
tree.heading("Course", text="Course")

tree.column("ID", width=50, anchor="center")
tree.column("Name", width=150)
tree.column("Father", width=150)
tree.column("Email", width=180)
tree.column("Phone", width=120)
tree.column("Course", width=120)

tree.pack()
# ---------------- FUNCTIONS ----------------

def clear_fields():
    global selected_id

    selected_id = ""

    name_var.set("")
    father_var.set("")
    email_var.set("")
    phone_var.set("")
    course_var.set("")
    search_var.set("")


def load_students():

    tree.delete(*tree.get_children())

    rows = get_students()

    for row in rows:
        tree.insert("", tk.END, values=row)


def add_data():

    if name_var.get() == "":
        messagebox.showerror("Error", "Name is required")
        return

    add_student(
        name_var.get(),
        father_var.get(),
        email_var.get(),
        phone_var.get(),
        course_var.get()
    )

    messagebox.showinfo("Success", "Student Added Successfully")

    load_students()
    clear_fields()


def update_data():

    global selected_id

    if selected_id == "":
        messagebox.showerror("Error", "Please select a student")
        return

    update_student(
        selected_id,
        name_var.get(),
        father_var.get(),
        email_var.get(),
        phone_var.get(),
        course_var.get()
    )

    messagebox.showinfo("Success", "Student Updated Successfully")

    load_students()
    clear_fields()


def delete_data():

    global selected_id

    if selected_id == "":
        messagebox.showerror("Error", "Please select a student")
        return

    delete_student(selected_id)

    messagebox.showinfo("Deleted", "Student Deleted Successfully")

    load_students()
    clear_fields()


def search_data():

    tree.delete(*tree.get_children())

    rows = search_student(search_var.get())

    for row in rows:
        tree.insert("", tk.END, values=row)
# ---------------- BUTTON FRAME ----------------

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_btn = tk.Button(
    button_frame,
    text="Add Student",
    width=15,
    bg="green",
    fg="white",
    command=add_data
)
add_btn.grid(row=0, column=0, padx=5)

update_btn = tk.Button(
    button_frame,
    text="Update Student",
    width=15,
    bg="blue",
    fg="white",
    command=update_data
)
update_btn.grid(row=0, column=1, padx=5)

delete_btn = tk.Button(
    button_frame,
    text="Delete Student",
    width=15,
    bg="red",
    fg="white",
    command=delete_data
)
delete_btn.grid(row=0, column=2, padx=5)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_fields
)
clear_btn.grid(row=0, column=3, padx=5)

search_btn = tk.Button(
    button_frame,
    text="Search",
    width=15,
    command=search_data
)
search_btn.grid(row=0, column=4, padx=5)

# ---------------- SELECT ROW ----------------

def select_student(event):

    global selected_id

    selected = tree.focus()

    if selected == "":
        return

    data = tree.item(selected)

    row = data["values"]

    if len(row) == 0:
        return

    selected_id = row[0]

    name_var.set(row[1])
    father_var.set(row[2])
    email_var.set(row[3])
    phone_var.set(row[4])
    course_var.set(row[5])


# ---------------- EVENTS ----------------

tree.bind("<ButtonRelease-1>", select_student)

# ---------------- LOAD DATA ----------------

load_students()

# ---------------- START WINDOW ----------------

root.mainloop()