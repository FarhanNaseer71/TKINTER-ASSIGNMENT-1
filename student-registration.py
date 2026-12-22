
import tkinter as tk
from tkinter import ttk, messagebox

# Initial class code - corrected and extended
root = tk.Tk()
root.title("Student Registration System")
root.geometry("700x750")
root.configure(bg="#eaf2f8")

# Original Label widget
title = tk.Label(root, text="Edge - Student Registration System",
                 font=("Arial", 20, "bold"),
                 bg="#154360", fg="white", pady=12)
title.pack(fill="x")

# Original class login section
login_frame = tk.LabelFrame(root, text="Student Login",
                            padx=10, pady=8)
login_frame.pack(padx=10, pady=5)

tk.Label(login_frame, text="Username:").grid(row=0, column=0)
username = tk.Entry(login_frame, width=18)
username.grid(row=0, column=1, padx=5)

tk.Label(login_frame, text="Password:").grid(row=0, column=2)
password = tk.Entry(login_frame, width=18, show="*")
password.grid(row=0, column=3, padx=5)

def sign_in():
    if username.get().strip() and password.get():
        password.delete(0, tk.END)
        messagebox.showinfo("Sign IN", "Demo sign-in completed.")
    else:
        messagebox.showwarning("Warning",
                               "Enter username and password.")

def sign_up():
    name.focus_set()

# Original Button widgets
signin = tk.Button(login_frame, text="Sign IN",
                   command=sign_in, width=12)
signin.grid(row=1, column=1, pady=5)

signup = tk.Button(login_frame, text="Sign UP",
                   command=sign_up, width=12)
signup.grid(row=1, column=3, pady=5)

# New Widget 1: Frame
frame = tk.Frame(root, bg="#eaf2f8", padx=20, pady=10)
frame.pack()

# Student name and ID
tk.Label(frame, text="Student Name:").grid(
    row=0, column=0, pady=5)
name = tk.Entry(frame, width=35)
name.grid(row=0, column=1)

tk.Label(frame, text="Student ID:").grid(
    row=1, column=0, pady=5)
sid = tk.Entry(frame, width=35)
sid.grid(row=1, column=1)

# New Widget 2: Spinbox
tk.Label(frame, text="Age:").grid(
    row=2, column=0, pady=5)
age = tk.Spinbox(frame, from_=16, to=60, width=15)
age.grid(row=2, column=1)

# New Widget 3: Radiobutton
gender = tk.StringVar(value="Male")

tk.Label(frame, text="Gender:").grid(row=3, column=0)

gf = tk.Frame(frame)
gf.grid(row=3, column=1)

tk.Radiobutton(gf, text="Male", variable=gender,
               value="Male").pack(side="left")

tk.Radiobutton(gf, text="Female", variable=gender,
               value="Female").pack(side="left")

# New Widget 4: Combobox
tk.Label(frame, text="Department:").grid(
    row=4, column=0, pady=5)

department = ttk.Combobox(
    frame, width=32, state="readonly",
    values=["Computer Science",
            "Software Engineering",
            "Information Technology",
            "Artificial Intelligence"]
)
department.grid(row=4, column=1)
department.current(0)

# New Widget 5: LabelFrame
skills = tk.LabelFrame(frame, text="Programming Skills")
skills.grid(row=5, column=0, columnspan=2,
            pady=8, sticky="ew")

# New Widget 6: Checkbutton
python_skill = tk.BooleanVar()
java_skill = tk.BooleanVar()
cpp_skill = tk.BooleanVar()

tk.Checkbutton(skills, text="Python",
               variable=python_skill).pack(side="left")

tk.Checkbutton(skills, text="Java",
               variable=java_skill).pack(side="left")

tk.Checkbutton(skills, text="C++",
               variable=cpp_skill).pack(side="left")

# New Widget 7: Listbox
tk.Label(frame, text="Subjects:").grid(row=6, column=0)

sf = tk.Frame(frame)
sf.grid(row=6, column=1)

subjects = tk.Listbox(
    sf, height=4, width=35,
    selectmode=tk.MULTIPLE,
    exportselection=False
)
subjects.pack(side="left")

for subject in [
    "Open Source Software Development",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Web Development",
    "Software Engineering"
]:
    subjects.insert(tk.END, subject)

# New Widget 8: Scrollbar
scroll = tk.Scrollbar(sf, command=subjects.yview)
scroll.pack(side="right", fill="y")
subjects.config(yscrollcommand=scroll.set)

# New Widget 9: Scale
tk.Label(frame, text="Semester:").grid(row=7, column=0)

semester = tk.Scale(
    frame, from_=1, to=8,
    orient=tk.HORIZONTAL, length=230
)
semester.grid(row=7, column=1)

# New Widget 10: Text
tk.Label(frame, text="Comments:").grid(row=8, column=0)

comments = tk.Text(frame, width=35, height=3)
comments.grid(row=8, column=1, pady=5)

# New Widget 11: Progressbar
tk.Label(frame, text="Progress:").grid(row=9, column=0)

progress = ttk.Progressbar(
    frame, length=250, maximum=100
)
progress.grid(row=9, column=1, pady=10)

# Submit function
def submit():
    if not name.get().strip() or not sid.get().strip():
        messagebox.showwarning("Warning",
                               "Enter Name and ID")
        return

    try:
        student_age = int(age.get())
        if not 16 <= student_age <= 60:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Warning",
                               "Enter an age between 16 and 60.")
        return

    selected_skills = []

    if python_skill.get():
        selected_skills.append("Python")
    if java_skill.get():
        selected_skills.append("Java")
    if cpp_skill.get():
        selected_skills.append("C++")

    selected_subjects = [
        subjects.get(i) for i in subjects.curselection()
    ]

    progress["value"] = 100

    messagebox.showinfo(
        "Registration Successful",
        f"Name: {name.get()}\n"
        f"ID: {sid.get()}\n"
        f"Age: {age.get()}\n"
        f"Gender: {gender.get()}\n"
        f"Department: {department.get()}\n"
        f"Skills: {', '.join(selected_skills)}\n"
        f"Subjects: {', '.join(selected_subjects)}\n"
        f"Semester: {semester.get()}\n"
        f"Comments: {comments.get('1.0', 'end').strip()}"
    )

# Reset function
def reset():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    name.delete(0, tk.END)
    sid.delete(0, tk.END)

    age.delete(0, tk.END)
    age.insert(0, "16")

    gender.set("Male")
    department.current(0)

    python_skill.set(False)
    java_skill.set(False)
    cpp_skill.set(False)

    subjects.selection_clear(0, tk.END)
    semester.set(1)

    comments.delete("1.0", tk.END)
    progress["value"] = 0

# Action buttons
buttons = tk.Frame(frame)
buttons.grid(row=10, column=0, columnspan=2, pady=10)

tk.Button(buttons, text="Submit", command=submit,
          bg="green", fg="white",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Reset", command=reset,
          bg="orange",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Exit", command=root.destroy,
          bg="red", fg="white",
          width=10).pack(side="left", padx=5)

# Original mainloop
root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox

# Initial class code - corrected and extended
root = tk.Tk()
root.title("Student Registration System")
root.geometry("700x750")
root.configure(bg="#eaf2f8")

# Original Label widget
title = tk.Label(root, text="Edge - Student Registration System",
                 font=("Arial", 20, "bold"),
                 bg="#154360", fg="white", pady=12)
title.pack(fill="x")

# Original class login section
login_frame = tk.LabelFrame(root, text="Student Login",
                            padx=10, pady=8)
login_frame.pack(padx=10, pady=5)

tk.Label(login_frame, text="Username:").grid(row=0, column=0)
username = tk.Entry(login_frame, width=18)
username.grid(row=0, column=1, padx=5)

tk.Label(login_frame, text="Password:").grid(row=0, column=2)
password = tk.Entry(login_frame, width=18, show="*")
password.grid(row=0, column=3, padx=5)

def sign_in():
    if username.get().strip() and password.get():
        password.delete(0, tk.END)
        messagebox.showinfo("Sign IN", "Demo sign-in completed.")
    else:
        messagebox.showwarning("Warning",
                               "Enter username and password.")

def sign_up():
    name.focus_set()

# Original Button widgets
signin = tk.Button(login_frame, text="Sign IN",
                   command=sign_in, width=12)
signin.grid(row=1, column=1, pady=5)

signup = tk.Button(login_frame, text="Sign UP",
                   command=sign_up, width=12)
signup.grid(row=1, column=3, pady=5)

# New Widget 1: Frame
frame = tk.Frame(root, bg="#eaf2f8", padx=20, pady=10)
frame.pack()

# Student name and ID
tk.Label(frame, text="Student Name:").grid(
    row=0, column=0, pady=5)
name = tk.Entry(frame, width=35)
name.grid(row=0, column=1)

tk.Label(frame, text="Student ID:").grid(
    row=1, column=0, pady=5)
sid = tk.Entry(frame, width=35)
sid.grid(row=1, column=1)

# New Widget 2: Spinbox
tk.Label(frame, text="Age:").grid(
    row=2, column=0, pady=5)
age = tk.Spinbox(frame, from_=16, to=60, width=15)
age.grid(row=2, column=1)

# New Widget 3: Radiobutton
gender = tk.StringVar(value="Male")

tk.Label(frame, text="Gender:").grid(row=3, column=0)

gf = tk.Frame(frame)
gf.grid(row=3, column=1)

tk.Radiobutton(gf, text="Male", variable=gender,
               value="Male").pack(side="left")

tk.Radiobutton(gf, text="Female", variable=gender,
               value="Female").pack(side="left")

# New Widget 4: Combobox
tk.Label(frame, text="Department:").grid(
    row=4, column=0, pady=5)

department = ttk.Combobox(
    frame, width=32, state="readonly",
    values=["Computer Science",
            "Software Engineering",
            "Information Technology",
            "Artificial Intelligence"]
)
department.grid(row=4, column=1)
department.current(0)

# New Widget 5: LabelFrame
skills = tk.LabelFrame(frame, text="Programming Skills")
skills.grid(row=5, column=0, columnspan=2,
            pady=8, sticky="ew")

# New Widget 6: Checkbutton
python_skill = tk.BooleanVar()
java_skill = tk.BooleanVar()
cpp_skill = tk.BooleanVar()

tk.Checkbutton(skills, text="Python",
               variable=python_skill).pack(side="left")

tk.Checkbutton(skills, text="Java",
               variable=java_skill).pack(side="left")

tk.Checkbutton(skills, text="C++",
               variable=cpp_skill).pack(side="left")

# New Widget 7: Listbox
tk.Label(frame, text="Subjects:").grid(row=6, column=0)

sf = tk.Frame(frame)
sf.grid(row=6, column=1)

subjects = tk.Listbox(
    sf, height=4, width=35,
    selectmode=tk.MULTIPLE,
    exportselection=False
)
subjects.pack(side="left")

for subject in [
    "Open Source Software Development",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Web Development",
    "Software Engineering"
]:
    subjects.insert(tk.END, subject)

# New Widget 8: Scrollbar
scroll = tk.Scrollbar(sf, command=subjects.yview)
scroll.pack(side="right", fill="y")
subjects.config(yscrollcommand=scroll.set)

# New Widget 9: Scale
tk.Label(frame, text="Semester:").grid(row=7, column=0)

semester = tk.Scale(
    frame, from_=1, to=8,
    orient=tk.HORIZONTAL, length=230
)
semester.grid(row=7, column=1)

# New Widget 10: Text
tk.Label(frame, text="Comments:").grid(row=8, column=0)

comments = tk.Text(frame, width=35, height=3)
comments.grid(row=8, column=1, pady=5)

# New Widget 11: Progressbar
tk.Label(frame, text="Progress:").grid(row=9, column=0)

progress = ttk.Progressbar(
    frame, length=250, maximum=100
)
progress.grid(row=9, column=1, pady=10)

# Submit function
def submit():
    if not name.get().strip() or not sid.get().strip():
        messagebox.showwarning("Warning",
                               "Enter Name and ID")
        return

    try:
        student_age = int(age.get())
        if not 16 <= student_age <= 60:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Warning",
                               "Enter an age between 16 and 60.")
        return

    selected_skills = []

    if python_skill.get():
        selected_skills.append("Python")
    if java_skill.get():
        selected_skills.append("Java")
    if cpp_skill.get():
        selected_skills.append("C++")

    selected_subjects = [
        subjects.get(i) for i in subjects.curselection()
    ]

    progress["value"] = 100

    messagebox.showinfo(
        "Registration Successful",
        f"Name: {name.get()}\n"
        f"ID: {sid.get()}\n"
        f"Age: {age.get()}\n"
        f"Gender: {gender.get()}\n"
        f"Department: {department.get()}\n"
        f"Skills: {', '.join(selected_skills)}\n"
        f"Subjects: {', '.join(selected_subjects)}\n"
        f"Semester: {semester.get()}\n"
        f"Comments: {comments.get('1.0', 'end').strip()}"
    )

# Reset function
def reset():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    name.delete(0, tk.END)
    sid.delete(0, tk.END)

    age.delete(0, tk.END)
    age.insert(0, "16")

    gender.set("Male")
    department.current(0)

    python_skill.set(False)
    java_skill.set(False)
    cpp_skill.set(False)

    subjects.selection_clear(0, tk.END)
    semester.set(1)

    comments.delete("1.0", tk.END)
    progress["value"] = 0

# Action buttons
buttons = tk.Frame(frame)
buttons.grid(row=10, column=0, columnspan=2, pady=10)

tk.Button(buttons, text="Submit", command=submit,
          bg="green", fg="white",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Reset", command=reset,
          bg="orange",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Exit", command=root.destroy,
          bg="red", fg="white",
          width=10).pack(side="left", padx=5)

# Original mainloop
root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox

# Initial class code - corrected and extended
root = tk.Tk()
root.title("Student Registration System")
root.geometry("700x750")
root.configure(bg="#eaf2f8")

# Original Label widget
title = tk.Label(root, text="Edge - Student Registration System",
                 font=("Arial", 20, "bold"),
                 bg="#154360", fg="white", pady=12)
title.pack(fill="x")

# Original class login section
login_frame = tk.LabelFrame(root, text="Student Login",
                            padx=10, pady=8)
login_frame.pack(padx=10, pady=5)

tk.Label(login_frame, text="Username:").grid(row=0, column=0)
username = tk.Entry(login_frame, width=18)
username.grid(row=0, column=1, padx=5)

tk.Label(login_frame, text="Password:").grid(row=0, column=2)
password = tk.Entry(login_frame, width=18, show="*")
password.grid(row=0, column=3, padx=5)

def sign_in():
    if username.get().strip() and password.get():
        password.delete(0, tk.END)
        messagebox.showinfo("Sign IN", "Demo sign-in completed.")
    else:
        messagebox.showwarning("Warning",
                               "Enter username and password.")

def sign_up():
    name.focus_set()

# Original Button widgets
signin = tk.Button(login_frame, text="Sign IN",
                   command=sign_in, width=12)
signin.grid(row=1, column=1, pady=5)

signup = tk.Button(login_frame, text="Sign UP",
                   command=sign_up, width=12)
signup.grid(row=1, column=3, pady=5)

# New Widget 1: Frame
frame = tk.Frame(root, bg="#eaf2f8", padx=20, pady=10)
frame.pack()

# Student name and ID
tk.Label(frame, text="Student Name:").grid(
    row=0, column=0, pady=5)
name = tk.Entry(frame, width=35)
name.grid(row=0, column=1)

tk.Label(frame, text="Student ID:").grid(
    row=1, column=0, pady=5)
sid = tk.Entry(frame, width=35)
sid.grid(row=1, column=1)

# New Widget 2: Spinbox
tk.Label(frame, text="Age:").grid(
    row=2, column=0, pady=5)
age = tk.Spinbox(frame, from_=16, to=60, width=15)
age.grid(row=2, column=1)

# New Widget 3: Radiobutton
gender = tk.StringVar(value="Male")

tk.Label(frame, text="Gender:").grid(row=3, column=0)

gf = tk.Frame(frame)
gf.grid(row=3, column=1)

tk.Radiobutton(gf, text="Male", variable=gender,
               value="Male").pack(side="left")

tk.Radiobutton(gf, text="Female", variable=gender,
               value="Female").pack(side="left")

# New Widget 4: Combobox
tk.Label(frame, text="Department:").grid(
    row=4, column=0, pady=5)

department = ttk.Combobox(
    frame, width=32, state="readonly",
    values=["Computer Science",
            "Software Engineering",
            "Information Technology",
            "Artificial Intelligence"]
)
department.grid(row=4, column=1)
department.current(0)

# New Widget 5: LabelFrame
skills = tk.LabelFrame(frame, text="Programming Skills")
skills.grid(row=5, column=0, columnspan=2,
            pady=8, sticky="ew")

# New Widget 6: Checkbutton
python_skill = tk.BooleanVar()
java_skill = tk.BooleanVar()
cpp_skill = tk.BooleanVar()

tk.Checkbutton(skills, text="Python",
               variable=python_skill).pack(side="left")

tk.Checkbutton(skills, text="Java",
               variable=java_skill).pack(side="left")

tk.Checkbutton(skills, text="C++",
               variable=cpp_skill).pack(side="left")

# New Widget 7: Listbox
tk.Label(frame, text="Subjects:").grid(row=6, column=0)

sf = tk.Frame(frame)
sf.grid(row=6, column=1)

subjects = tk.Listbox(
    sf, height=4, width=35,
    selectmode=tk.MULTIPLE,
    exportselection=False
)
subjects.pack(side="left")

for subject in [
    "Open Source Software Development",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Web Development",
    "Software Engineering"
]:
    subjects.insert(tk.END, subject)

# New Widget 8: Scrollbar
scroll = tk.Scrollbar(sf, command=subjects.yview)
scroll.pack(side="right", fill="y")
subjects.config(yscrollcommand=scroll.set)

# New Widget 9: Scale
tk.Label(frame, text="Semester:").grid(row=7, column=0)

semester = tk.Scale(
    frame, from_=1, to=8,
    orient=tk.HORIZONTAL, length=230
)
semester.grid(row=7, column=1)

# New Widget 10: Text
tk.Label(frame, text="Comments:").grid(row=8, column=0)

comments = tk.Text(frame, width=35, height=3)
comments.grid(row=8, column=1, pady=5)

# New Widget 11: Progressbar
tk.Label(frame, text="Progress:").grid(row=9, column=0)

progress = ttk.Progressbar(
    frame, length=250, maximum=100
)
progress.grid(row=9, column=1, pady=10)

# Submit function
def submit():
    if not name.get().strip() or not sid.get().strip():
        messagebox.showwarning("Warning",
                               "Enter Name and ID")
        return

    try:
        student_age = int(age.get())
        if not 16 <= student_age <= 60:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Warning",
                               "Enter an age between 16 and 60.")
        return

    selected_skills = []

    if python_skill.get():
        selected_skills.append("Python")
    if java_skill.get():
        selected_skills.append("Java")
    if cpp_skill.get():
        selected_skills.append("C++")

    selected_subjects = [
        subjects.get(i) for i in subjects.curselection()
    ]

    progress["value"] = 100

    messagebox.showinfo(
        "Registration Successful",
        f"Name: {name.get()}\n"
        f"ID: {sid.get()}\n"
        f"Age: {age.get()}\n"
        f"Gender: {gender.get()}\n"
        f"Department: {department.get()}\n"
        f"Skills: {', '.join(selected_skills)}\n"
        f"Subjects: {', '.join(selected_subjects)}\n"
        f"Semester: {semester.get()}\n"
        f"Comments: {comments.get('1.0', 'end').strip()}"
    )

# Reset function
def reset():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    name.delete(0, tk.END)
    sid.delete(0, tk.END)

    age.delete(0, tk.END)
    age.insert(0, "16")

    gender.set("Male")
    department.current(0)

    python_skill.set(False)
    java_skill.set(False)
    cpp_skill.set(False)

    subjects.selection_clear(0, tk.END)
    semester.set(1)

    comments.delete("1.0", tk.END)
    progress["value"] = 0

# Action buttons
buttons = tk.Frame(frame)
buttons.grid(row=10, column=0, columnspan=2, pady=10)

tk.Button(buttons, text="Submit", command=submit,
          bg="green", fg="white",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Reset", command=reset,
          bg="orange",
          width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Exit", command=root.destroy,
          bg="red", fg="white",
          width=10).pack(side="left", padx=5)

# Original mainloop
root.mainloop()
