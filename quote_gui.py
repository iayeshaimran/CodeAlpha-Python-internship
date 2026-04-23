import tkinter as tk
import random

quotes = [
    "Believe in yourself - Unknown",
    "Stay positive, work hard - Unknown",
    "Success is not final - Winston Churchill",
    "Dream big and dare to fail - Norman Vaughan",
    "Do something today that your future self will thank you for - Unknown"
]

def show_quote():
    quote = random.choice(quotes)
    quote_label.config(text=quote)

# Window
root = tk.Tk()
root.title("Quote Generator")
root.geometry("500x300")
root.config(bg="#1e1e2f")  # dark background

# Title
title = tk.Label(root, text="Quote Generator", 
                 font=("Arial", 18, "bold"), 
                 bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Quote Label
quote_label = tk.Label(root, 
                       text="Click button to get a quote",
                       font=("Arial", 12),
                       wraplength=400,
                       bg="#1e1e2f",
                       fg="#00ffcc")
quote_label.pack(pady=30)

# Button
button = tk.Button(root, 
                   text="New Quote",
                   font=("Arial", 12, "bold"),
                   bg="#00ffcc",
                   fg="black",
                   padx=10,
                   pady=5,
                   command=show_quote)
button.pack()

root.mainloop()