
import tkinter as tk
from tkinter import messagebox
from database import add_marks, view_marks, create_table

create_table()


# SAVE MARKS
def save_marks():
    try:
        student_id = int(id_entry.get())
        subject = subject_entry.get().strip()
        total = int(total_entry.get())
        obtained = int(obtained_entry.get())

        if not subject:
            messagebox.showwarning("Warning", "Enter Subject Name")
            return

        if total <= 0 or obtained < 0 or obtained > total:
            messagebox.showerror("Error", "Enter valid marks")
            return

        add_marks(student_id, subject, total, obtained)

        messagebox.showinfo("Success", "Marks Saved Successfully!")

        id_entry.delete(0, tk.END)
        subject_entry.delete(0, tk.END)
        total_entry.delete(0, tk.END)
        obtained_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


# VIEW MARKS WITH GRADE
def show_marks():
    records = view_marks()

    window = tk.Toplevel(root)
    window.title("Student Marks")
    window.geometry("850x450")

    tk.Label(
        window,
        text="STUDENT MARKS",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    if not records:
        tk.Label(window, text="No Marks Records").pack()
        return

    for record in records:
        obtained = record[4]
        total = record[3]

        percentage = (obtained / total) * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "D"

        details = (
            f"ID: {record[0]} | "
            f"Student ID: {record[1]} | "
            f"Subject: {record[2]} | "
            f"Total: {total} | "
            f"Obtained: {obtained} | "
            f"Percentage: {percentage:.2f}% | "
            f"Grade: {grade}"
        )

        tk.Label(
            window,
            text=details,
            font=("Arial", 10)
        ).pack(pady=5)


# MAIN WINDOW
root = tk.Tk()
root.title("Marks Management")
root.geometry("450x550")

tk.Label(
    root,
    text="MARKS MANAGEMENT",
    font=("Arial", 18, "bold")
).pack(pady=20)


# STUDENT ID
tk.Label(root, text="Student ID").pack()
id_entry = tk.Entry(root)
id_entry.pack(pady=5)


# SUBJECT
tk.Label(root, text="Subject").pack()
subject_entry = tk.Entry(root)
subject_entry.pack(pady=5)


# TOTAL MARKS
tk.Label(root, text="Total Marks").pack()
total_entry = tk.Entry(root)
total_entry.pack(pady=5)


# OBTAINED MARKS
tk.Label(root, text="Obtained Marks").pack()
obtained_entry = tk.Entry(root)
obtained_entry.pack(pady=5)


# SAVE BUTTON
tk.Button(
    root,
    text="Save Marks",
    command=save_marks,
    bg="green",
    fg="white"
).pack(pady=15)


# VIEW BUTTON
tk.Button(
    root,
    text="View Marks",
    command=show_marks,
    bg="blue",
    fg="white"
).pack(pady=10)


root.mainloop()
