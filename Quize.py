import tkinter as tk
from tkinter import messagebox
import random

QUESTIONS = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Pune", "Nashik"],
        "answer": "Delhi"
    },
    {
        "question": "Python is a?",
        "options": ["Language", "Animal", "Browser", "Database"],
        "answer": "Language"
    },
    {
        "question": "2 + 2 = ?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["#", "//", "@", "*"],
        "answer": "#"
    },
    {
        "question": "HTML stands for?",
        "options": [
            "Hyper Text Markup Language",
            "High Text Machine Language",
            "Home Tool Markup Language",
            "None"
        ],
        "answer": "Hyper Text Markup Language"
    }
]

class OnlineExam:

    def __init__(self, root):
        self.root = root
        self.root.title("Online Examination System Pro")
        self.root.geometry("900x600")
        self.root.configure(bg="#0f172a")

        self.score = 0
        self.current_question = 0
        self.time_left = 60

        random.shuffle(QUESTIONS)
        self.questions = QUESTIONS

        self.login_page()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def login_page(self):

        self.clear_window()

        header = tk.Frame(self.root, bg="#1e293b", height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🎓 ONLINE EXAMINATION SYSTEM PRO",
            font=("Segoe UI", 22, "bold"),
            bg="#1e293b",
            fg="#38bdf8"
        ).pack(pady=18)

        card = tk.Frame(
            self.root,
            bg="#f8fafc",
            padx=30,
            pady=30
        )
        card.pack(pady=50)

        tk.Label(
            card,
            text="Enter Student Name",
            font=("Segoe UI", 14, "bold"),
            bg="#f8fafc"
        ).pack()

        self.name_entry = tk.Entry(
            card,
            font=("Segoe UI", 12),
            width=30
        )
        self.name_entry.pack(pady=20)

        tk.Button(
            card,
            text="Start Exam",
            font=("Segoe UI", 12, "bold"),
            bg="#2563eb",
            fg="white",
            padx=20,
            pady=10,
            command=self.start_exam
        ).pack()

    def start_exam(self):

        self.student_name = self.name_entry.get().strip()

        if not self.student_name:
            messagebox.showerror(
                "Error",
                "Please enter your name."
            )
            return

        self.show_exam()

    def show_exam(self):

        self.clear_window()

        self.timer_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14, "bold"),
            bg="#0f172a",
            fg="#facc15"
        )
        self.timer_label.pack(pady=10)

        self.question_label = tk.Label(
            self.root,
            text="",
            wraplength=700,
            font=("Segoe UI", 16, "bold"),
            bg="#0f172a",
            fg="white"
        )
        self.question_label.pack(pady=20)

        self.answer_var = tk.StringVar()

        self.radio_buttons = []

        for i in range(4):
            rb = tk.Radiobutton(
                self.root,
                variable=self.answer_var,
                value="",
                bg="#334155",
                fg="white",
                selectcolor="#1e293b",
                font=("Segoe UI", 12),
                width=30,
                anchor="w"
            )
            rb.pack(pady=5)

            self.radio_buttons.append(rb)

        tk.Button(
            self.root,
            text="Next Question",
            font=("Segoe UI", 12, "bold"),
            bg="#22c55e",
            fg="white",
            padx=20,
            pady=10,
            command=self.next_question
        ).pack(pady=20)

        self.load_question()
        self.update_timer()

    def load_question(self):

        q = self.questions[self.current_question]

        self.question_label.config(
            text=f"Question {self.current_question + 1}\n\n{q['question']}"
        )

        self.answer_var.set("")

        for i in range(4):
            self.radio_buttons[i].config(
                text=q["options"][i],
                value=q["options"][i]
            )

    def next_question(self):

        selected = self.answer_var.get()

        if selected == self.questions[self.current_question]["answer"]:
            self.score += 1

        self.current_question += 1

        if self.current_question >= len(self.questions):
            self.show_result()
        else:
            self.load_question()

    def update_timer(self):

        self.timer_label.config(
            text=f"⏱ Time Left: {self.time_left} seconds"
        )

        if self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.show_result()

    def show_result(self):

        total = len(self.questions)

        percentage = (self.score / total) * 100

        if percentage >= 80:
            rank = "Excellent"
        elif percentage >= 60:
            rank = "Good"
        elif percentage >= 40:
            rank = "Average"
        else:
            rank = "Needs Improvement"

        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(
                f"{self.student_name} | "
                f"{self.score}/{total} | "
                f"{percentage:.2f}% | "
                f"{rank}\n"
            )

        messagebox.showinfo(
            "Exam Result",
            f"Student: {self.student_name}\n\n"
            f"Score: {self.score}/{total}\n"
            f"Percentage: {percentage:.2f}%\n"
            f"Rank: {rank}"
        )

        self.root.destroy()

root = tk.Tk()
app = OnlineExam(root)
root.mainloop()