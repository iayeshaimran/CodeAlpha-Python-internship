import tkinter as tk

flashcards = [
    ("What is the capital of Pakistan?", "Islamabad"),
    ("What is 2 + 2?", "4"),
    ("What is the color of sky?", "Blue")
]

index = 0

def show_answer():
    question_label.config(text=flashcards[index][1])

def next_card():
    global index
    index = (index + 1) % len(flashcards)
    question_label.config(text=flashcards[index][0])

# Window
root = tk.Tk()
root.title("Flashcard App")
root.geometry("500x300")
root.config(bg="#1e1e2f")

# Title
title = tk.Label(root, text="Flashcard App",
                 font=("Arial", 18, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Question Label
question_label = tk.Label(root,
                          text=flashcards[index][0],
                          font=("Arial", 14),
                          wraplength=400,
                          bg="#1e1e2f",
                          fg="#00ffcc")
question_label.pack(pady=40)

# Buttons
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack()

show_btn = tk.Button(btn_frame, text="Show Answer",
                     command=show_answer,
                     bg="#00ffcc", fg="black", padx=10)
show_btn.grid(row=0, column=0, padx=10)

next_btn = tk.Button(btn_frame, text="Next",
                     command=next_card,
                     bg="#ffcc00", fg="black", padx=10)
next_btn.grid(row=0, column=1, padx=10)

root.mainloop()