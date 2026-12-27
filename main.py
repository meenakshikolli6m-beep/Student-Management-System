
import tkinter as tk
import subprocess
import sys
import os


# PROJECT FOLDER
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# OPEN MODULES
def open_module(filename):
    path = os.path.join(BASE_DIR, filename)
    subprocess.Popen([sys.executable, path])


def open_student():
    open_module("student.py")


def open_attendance():
    open_module("attendance.py")


def open_marks():
    open_module("marks.py")


# MAIN WINDOW
root = tk.Tk()
root.title("Student Management System")
root.geometry("750x650")
root.config(bg="#F0F4F8")
root.resizable(False, False)


# HEADER
header = tk.Frame(root, bg="#172B4D", height=160)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 23, "bold"),
    bg="#172B4D",
    fg="white"
).pack(pady=(35, 8))

tk.Label(
    header,
    text="Manage Students | Attendance | Marks",
    font=("Arial", 12),
    bg="#172B4D",
    fg="#D6E4F0"
).pack()


# WELCOME SECTION
tk.Label(
    root,
    text="Welcome to Dashboard",
    font=("Arial", 19, "bold"),
    bg="#F0F4F8",
    fg="#172B4D"
).pack(pady=(25, 5))

tk.Label(
    root,
    text="Select a module to continue",
    font=("Arial", 11),
    bg="#F0F4F8",
    fg="#667085"
).pack(pady=5)


# BUTTON FRAME
button_frame = tk.Frame(root, bg="#F0F4F8")
button_frame.pack(pady=25)


# BUTTON CREATION FUNCTION
def create_button(parent, text, command, color):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 13, "bold"),
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        width=30,
        height=2,
        relief="flat",
        cursor="hand2",
        bd=0
    )


# STUDENT BUTTON
create_button(
    button_frame,
    "STUDENT MANAGEMENT",
    open_student,
    "#2874A6"
).pack(pady=10)


# ATTENDANCE BUTTON
create_button(
    button_frame,
    "ATTENDANCE MANAGEMENT",
    open_attendance,
    "#7651A8"
).pack(pady=10)


# MARKS BUTTON
create_button(
    button_frame,
    "MARKS MANAGEMENT",
    open_marks,
    "#239B70"
).pack(pady=10)


# EXIT BUTTON
tk.Button(
    root,
    text="EXIT APPLICATION",
    command=root.destroy,
    font=("Arial", 11, "bold"),
    bg="#D64545",
    fg="white",
    activebackground="#B83232",
    activeforeground="white",
    width=22,
    height=2,
    relief="flat",
    cursor="hand2"
).pack(pady=15)


# FOOTER
tk.Label(
    root,
    text="Student Management System | Python + Tkinter + SQLite",
    font=("Arial", 9),
    bg="#F0F4F8",
    fg="#667085"
).pack(side="bottom", pady=12)


root.mainloop()
