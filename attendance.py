import tkinter as tk
from tkinter import messagebox
from datetime import date
from database import mark_attendance, view_attendance

def save_attendance():
    try:
        student_id = int(id_entry.get())
        status = status_var.get()
        today = date.today().isoformat()

        mark_attendance(student_id, today, status)

        messagebox.showinfo(
            "Success",
            "Attendance Saved Successfully!"
        )

        id_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid Student ID"
        )


def show_attendance():
    records = view_attendance()

    window = tk.Toplevel(root)
    window.title("Attendance Records")
    window.geometry("450x400")

    tk.Label(
        window,
        text="ATTENDANCE RECORDS",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    if not records:
        tk.Label(window, text="No Attendance Records").pack()
        return

    for record in records:
        details = (
            f"ID: {record[0]} | "
            f"Student ID: {record[1]} | "
            f"Date: {record[2]} | "
            f"Status: {record[3]}"
        )

        tk.Label(window, text=details).pack(pady=5)


root = tk.Tk()
root.title("Student Attendance Management")
root.geometry("400x400")

tk.Label(
    root,
    text="ATTENDANCE MANAGEMENT",
    font=("Arial", 18, "bold")
).pack(pady=20)

tk.Label(root, text="Student ID").pack()

id_entry = tk.Entry(root)
id_entry.pack(pady=10)

tk.Label(root, text="Select Attendance").pack()

status_var = tk.StringVar(value="Present")

tk.Radiobutton(
    root,
    text="Present",
    variable=status_var,
    value="Present"
).pack()

tk.Radiobutton(
    root,
    text="Absent",
    variable=status_var,
    value="Absent"
).pack()

tk.Button(
    root,
    text="Save Attendance",
    command=save_attendance,
    bg="green",
    fg="white"
).pack(pady=15)

tk.Button(
    root,
    text="View Attendance",
    command=show_attendance,
    bg="blue",
    fg="white"
).pack(pady=10)

root.mainloop()