
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Registration System")
root.geometry("600x630")
root.configure(bg="#eaf2f8")

# 1. Label
tk.Label(root, text="Student Registration System",
         font=("Arial", 20, "bold"),
         bg="#154360", fg="white", pady=12).pack(fill="x")

# 2. Frame
frame = tk.Frame(root, bg="#eaf2f8", padx=20, pady=10)
frame.pack()

# 3. Entry
tk.Label(frame, text="Student Name:").grid(row=0, column=0, pady=5)
name = tk.Entry(frame, width=35)
name.grid(row=0, column=1)

tk.Label(frame, text="Student ID:").grid(row=1, column=0, pady=5)
sid = tk.Entry(frame, width=35)
sid.grid(row=1, column=1)

# 4. Spinbox
tk.Label(frame, text="Age:").grid(row=2, column=0, pady=5)
age = tk.Spinbox(frame, from_=16, to=60, width=15)
age.grid(row=2, column=1)

# 5. Radiobutton
gender = tk.StringVar(value="Male")
tk.Label(frame, text="Gender:").grid(row=3, column=0)
gf = tk.Frame(frame)
gf.grid(row=3, column=1)
tk.Radiobutton(gf, text="Male", variable=gender,
               value="Male").pack(side="left")
tk.Radiobutton(gf, text="Female", variable=gender,
               value="Female").pack(side="left")

# 6. Combobox
tk.Label(frame, text="Department:").grid(row=4, column=0, pady=5)
department = ttk.Combobox(frame, width=32, state="readonly",
    values=["Computer Science", "Software Engineering",
            "Information Technology", "Artificial Intelligence"])
department.grid(row=4, column=1)
department.current(0)

# 7. LabelFrame
skills = tk.LabelFrame(frame, text="Programming Skills")
skills.grid(row=5, column=0, columnspan=2, pady=8, sticky="ew")

# 8. Checkbutton
python = tk.BooleanVar()
java = tk.BooleanVar()
cpp = tk.BooleanVar()

tk.Checkbutton(skills, text="Python", variable=python).pack(side="left")
tk.Checkbutton(skills, text="Java", variable=java).pack(side="left")
tk.Checkbutton(skills, text="C++", variable=cpp).pack(side="left")

# 9. Listbox
tk.Label(frame, text="Subjects:").grid(row=6, column=0)
sf = tk.Frame(frame)
sf.grid(row=6, column=1)

subjects = tk.Listbox(sf, height=4, width=35,
                      selectmode=tk.MULTIPLE,
                      exportselection=False)
subjects.pack(side="left")

for subject in ["Open Source Software Development",
                "Database Systems", "Computer Networks",
                "Operating Systems", "Web Development",
                "Software Engineering"]:
    subjects.insert(tk.END, subject)

# 10. Scrollbar
scroll = tk.Scrollbar(sf, command=subjects.yview)
scroll.pack(side="right", fill="y")
subjects.config(yscrollcommand=scroll.set)

# 11. Scale
tk.Label(frame, text="Semester:").grid(row=7, column=0)
semester = tk.Scale(frame, from_=1, to=8,
                    orient=tk.HORIZONTAL, length=230)
semester.grid(row=7, column=1)

# 12. Text
tk.Label(frame, text="Comments:").grid(row=8, column=0)
comments = tk.Text(frame, width=35, height=3)
comments.grid(row=8, column=1, pady=5)

# 13. Progressbar
tk.Label(frame, text="Progress:").grid(row=9, column=0)
progress = ttk.Progressbar(frame, length=250, maximum=100)
progress.grid(row=9, column=1, pady=10)

def submit():
    if not name.get().strip() or not sid.get().strip():
        messagebox.showwarning("Warning", "Enter Name and ID")
        return

    selected_skills = []
    if python.get():
        selected_skills.append("Python")
    if java.get():
        selected_skills.append("Java")
    if cpp.get():
        selected_skills.append("C++")

    selected_subjects = [
        subjects.get(i) for i in subjects.curselection()
    ]

    progress["value"] = 100

    messagebox.showinfo("Registration Successful",
        f"Name: {name.get()}\n"
        f"ID: {sid.get()}\n"
        f"Age: {age.get()}\n"
        f"Gender: {gender.get()}\n"
        f"Department: {department.get()}\n"
        f"Skills: {', '.join(selected_skills)}\n"
        f"Subjects: {', '.join(selected_subjects)}\n"
        f"Semester: {semester.get()}\n"
        f"Comments: {comments.get('1.0', 'end').strip()}")

def reset():
    name.delete(0, tk.END)
    sid.delete(0, tk.END)
    age.delete(0, tk.END)
    age.insert(0, "16")
    gender.set("Male")
    department.current(0)
    python.set(False)
    java.set(False)
    cpp.set(False)
    subjects.selection_clear(0, tk.END)
    semester.set(1)
    comments.delete("1.0", tk.END)
    progress["value"] = 0

# 14. Button
buttons = tk.Frame(frame)
buttons.grid(row=10, column=0, columnspan=2, pady=10)

tk.Button(buttons, text="Submit", command=submit,
          bg="green", fg="white", width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Reset", command=reset,
          bg="orange", width=10).pack(side="left", padx=5)

tk.Button(buttons, text="Exit", command=root.destroy,
          bg="red", fg="white", width=10).pack(side="left", padx=5)

root.mainloop()
