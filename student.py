import tkinter as tk
from database import create_table

create_table()
from tkinter import messagebox
from database import add_student, search_student, update_student, delete_student
from database import create_table
create_table()
def save_student():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if not name or not age or not course:
        messagebox.showwarning("Warning", "Please fill required details")
        return

    try:
        add_student(name, int(age), course, email, phone)
        messagebox.showinfo("Success", "Student Added Successfully!")

        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        course_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Age must be a number")


root = tk.Tk()
root.title("Student Registration")
root.geometry("500x900")

tk.Label(root, text="STUDENT REGISTRATION",
         font=("Arial", 18, "bold")).pack(pady=20)

fields = ["Name", "Age", "Course", "Email", "Phone"]
entries = []

for field in fields:
    tk.Label(root, text=field, font=("Arial", 12)).pack()
    entry = tk.Entry(root, width=35)
    entry.pack(pady=5)
    entries.append(entry)

name_entry, age_entry, course_entry, email_entry, phone_entry = entries

tk.Button(root, text="Add Student",
          command=save_student,
          bg="green", fg="white",
          font=("Arial", 12)).pack(pady=20)
def show_students():
    from database import view_students

    records = view_students()

    window = tk.Toplevel(root)
    window.title("All Students")
    window.geometry("600x400")

    tk.Label(
        window,
        text="ALL STUDENTS",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    for student in records:
        details = (
            f"ID: {student[0]} | "
            f"Name: {student[1]} | "
            f"Age: {student[2]} | "
            f"Course: {student[3]} | "
            f"Email: {student[4]} | "
            f"Phone: {student[5]}"
        )

        tk.Label(
            window,
            text=details,
            font=("Arial", 10)
        ).pack(pady=5)
        
tk.Button(
    root,
    text="View All Students",
    command=show_students,
    bg="blue",
    fg="white"
).pack(pady=10)
def search_student_window():
    window = tk.Toplevel(root)
    window.title("Search Student")
    window.geometry("400x350")

    tk.Label(
        window,
        text="SEARCH STUDENT",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    search_entry = tk.Entry(window, width=30)
    search_entry.pack(pady=10)

    result_label = tk.Label(window, text="")
    result_label.pack(pady=10)

    def search():
        name = search_entry.get()

        records = search_student(name)

        result_label.config(text="")

        if records:
            result = ""
            for student in records:
                result += (
                    f"ID: {student[0]}\n"
                    f"Name: {student[1]}\n"
                    f"Age: {student[2]}\n"
                    f"Course: {student[3]}\n"
                    f"Email: {student[4]}\n"
                    f"Phone: {student[5]}\n\n"
                )

            result_label.config(text=result)
        else:
            result_label.config(text="Student Not Found!")

    tk.Button(
        window,
        text="Search",
        command=search,
        bg="blue",
        fg="white"
    ).pack(pady=10)
tk.Button(
    root,
    text="Search Student",
    command=search_student_window,
    bg="orange",
    fg="white"
).pack(pady=10)
def update_student_window():

    window = tk.Toplevel(root)
    window.title("Update Student")
    window.geometry("400x550")

    tk.Label(
        window,
        text="UPDATE STUDENT",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Label(window, text="Student ID").pack()
    id_entry = tk.Entry(window)
    id_entry.pack(pady=5)

    fields = ["Name", "Age", "Course", "Email", "Phone"]
    entries = []

    for field in fields:
        tk.Label(window, text=field).pack()
        entry = tk.Entry(window)
        entry.pack(pady=5)
        entries.append(entry)

    def save_update():
        try:
            student_id = int(id_entry.get())
            name, age, course, email, phone = [
                e.get() for e in entries
            ]

            if not name or not age or not course:
                messagebox.showwarning(
                    "Warning", "Fill required details"
                )
                return

            updated = update_student(
                student_id, name, int(age),
                course, email, phone
            )

            if updated:
                messagebox.showinfo(
                    "Success", "Student Updated Successfully!"
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error", "Student ID Not Found!"
                )

        except ValueError:
            messagebox.showerror(
                "Error", "Enter a valid ID and Age"
            )

    tk.Button(
        window,
        text="Update Student",
        command=save_update,
        bg="green",
        fg="white"
    ).pack(pady=15)
tk.Button(
    root,
    text="Update Student",
    command=update_student_window,
    bg="purple",
    fg="white"
).pack(pady=10)
print("Update button created successfully")
def delete_student_window():

    window = tk.Toplevel(root)
    window.title("Delete Student")
    window.geometry("350x250")

    tk.Label(
        window,
        text="DELETE STUDENT",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    tk.Label(window, text="Enter Student ID").pack()

    id_entry = tk.Entry(window)
    id_entry.pack(pady=10)

    def delete_record():
        try:
            student_id = int(id_entry.get())

            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this student?"
            )

            if confirm:
                deleted = delete_student(student_id)

                if deleted:
                    messagebox.showinfo(
                        "Success",
                        "Student Deleted Successfully!"
                    )
                    window.destroy()
                else:
                    messagebox.showerror(
                        "Error",
                        "Student ID Not Found!"
                    )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Student ID"
            )

    tk.Button(
        window,
        text="Delete Student",
        command=delete_record,
        bg="red",
        fg="white"
    ).pack(pady=15)

tk.Button(
    root,
    text="Delete Student",
    command=delete_student_window,
    bg="red",
    fg="white"
).pack(pady=10)


def open_attendance():
    import attendance


tk.Button(
    root,
    text="Attendance Management",
    command=open_attendance,
    bg="purple",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)


root.mainloop()


