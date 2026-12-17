```python
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)


def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for student in students:
        table.insert("", tk.END, values=(
            student["id"],
            student["name"],
            student["age"],
            student["department"]
        ))


def add_student():
    student_id = id_entry.get().strip()
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    department = department_entry.get().strip()

    if not student_id or not name or not age or not department:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    if any(s["id"] == student_id for s in students):
        messagebox.showerror("Error", "Student ID already exists!")
        return

    try:
        age = int(age)
        if age <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid age!")
        return

    students.append({
        "id": student_id,
        "name": name,
        "age": age,
        "department": department
    })

    save_students()
    refresh_table()
    clear_fields()

    messagebox.showinfo("Success", "Student added successfully!")


def select_student(event):
    selected = table.selection()

    if selected:
        values = table.item(selected[0], "values")

        clear_fields()

        id_entry.insert(0, values[0])
        name_entry.insert(0, values[1])
        age_entry.insert(0, values[2])
        department_entry.insert(0, values[3])


def update_student():
    student_id = id_entry.get().strip()

    for student in students:
        if student["id"] == student_id:
            try:
                new_age = int(age_entry.get())
                if new_age <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Enter a valid age!")
                return

            if not name_entry.get().strip() or not department_entry.get().strip():
                messagebox.showwarning("Warning", "Fill all fields!")
                return

            student["name"] = name_entry.get().strip()
            student["age"] = new_age
            student["department"] = department_entry.get().strip()

            save_students()
            refresh_table()
            clear_fields()

            messagebox.showinfo("Success", "Student updated!")
            return

    messagebox.showerror("Error", "Student not found!")


def delete_student():
    student_id = id_entry.get().strip()

    for student in students:
        if student["id"] == student_id:
            confirm = messagebox.askyesno(
                "Confirm", "Delete this student?"
            )

            if confirm:
                students.remove(student)
                save_students()
                refresh_table()
                clear_fields()

                messagebox.showinfo("Success", "Student deleted!")
            return

    messagebox.showerror("Error", "Student not found!")


def search_student():
    student_id = id_entry.get().strip()

    for item in table.get_children():
        table.delete(item)

    for student in students:
        if student["id"] == student_id:
            table.insert("", tk.END, values=(
                student["id"],
                student["name"],
                student["age"],
                student["department"]
            ))
            return

    messagebox.showinfo("Search", "Student not found!")
    refresh_table()


# Main Window
root = tk.Tk()
root.title("Student Management System")
root.geometry("900x600")
root.configure(bg="#f0f2f5")

students = load_students()

title = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#f0f2f5",
    fg="#243b55"
)
title.pack(pady=20)

form = tk.Frame(root, bg="white", padx=20, pady=20)
form.pack(pady=10, padx=30, fill="x")

fields = ["Student ID", "Name", "Age", "Department"]
entries = []

for row, field in enumerate(fields):
    tk.Label(
        form, text=field, font=("Arial", 11, "bold"),
        bg="white"
    ).grid(row=row, column=0, padx=10, pady=8, sticky="w")

    entry = tk.Entry(form, font=("Arial", 11), width=35)
    entry.grid(row=row, column=1, padx=10, pady=8)

    entries.append(entry)

id_entry, name_entry, age_entry, department_entry = entries

buttons = tk.Frame(root, bg="#f0f2f5")
buttons.pack(pady=15)

tk.Button(
    buttons, text="Add Student", width=15,
    command=add_student, bg="#198754", fg="white"
).grid(row=0, column=0, padx=5)

tk.Button(
    buttons, text="Update Student", width=15,
    command=update_student, bg="#0d6efd", fg="white"
).grid(row=0, column=1, padx=5)

tk.Button(
    buttons, text="Delete Student", width=15,
    command=delete_student, bg="#dc3545", fg="white"
).grid(row=0, column=2, padx=5)

tk.Button(
    buttons, text="Search Student", width=15,
    command=search_student, bg="#6f42c1", fg="white"
).grid(row=0, column=3, padx=5)

tk.Button(
    buttons, text="Clear", width=12,
    command=clear_fields
).grid(row=0, column=4, padx=5)

table_frame = tk.Frame(root)
table_frame.pack(padx=30, pady=10, fill="both", expand=True)

columns = ("ID", "Name", "Age", "Department")

table = ttk.Treeview(
    table_frame, columns=columns, show="headings"
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150, anchor="center")

table.pack(fill="both", expand=True)

table.bind("<<TreeviewSelect>>", select_student)

refresh_table()

root.mainloop()
```
