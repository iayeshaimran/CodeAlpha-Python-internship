import tkinter as tk
import random

number = random.randint(1, 10)

def check_guess():
    try:
        guess = int(entry.get())
        
        if guess < number:
            result_label.config(text="Too low!")
        elif guess > number:
            result_label.config(text="Too high!")
        else:
            result_label.config(text="🎉 Correct! You guessed it.")
    except:
        result_label.config(text="Enter a valid number!")

# Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x250")
root.config(bg="#1e1e2f")

# Title
title = tk.Label(root, text="Guess the Number (1-10)",
                 font=("Arial", 16, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Entry box
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

# Button
button = tk.Button(root, text="Check",
                   command=check_guess,
                   bg="#00ffcc", fg="black")
button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="",
                        font=("Arial", 12),
                        bg="#1e1e2f",
                        fg="#00ffcc")
result_label.pack(pady=10)

root.mainloop()