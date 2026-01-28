import tkinter as tk
from tkinter import messagebox
import random
import string

def generate():
    try:
        length = int(entry_length.get())
        chars = ""
        if var_upper.get(): chars += string.ascii_uppercase
        if var_lower.get(): chars += string.ascii_lowercase
        if var_digits.get(): chars += string.digits
        if var_symbols.get(): chars += string.punctuation

        if not chars:
            messagebox.showerror("Error", "Select at least one option")
            return

        password = ''.join(random.choice(chars) for _ in range(length))
        entry_pass.delete(0, tk.END)
        entry_pass.insert(0, password)
    except ValueError:
        messagebox.showerror("Error", "Invalid length")

def copy():
    root.clipboard_clear()
    root.clipboard_append(entry_pass.get())
    messagebox.showinfo("Arnav's App", "Copied to clipboard")

root = tk.Tk()
root.title("Password Gen | Arnav Katyal") # Personalized Title
root.geometry("350x480")

# Personalized Header
tk.Label(root, text="Arnav's Password Gen", font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(root, text="Length:").pack()
entry_length = tk.Entry(root)
entry_length.insert(0, "12")
entry_length.pack()

var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Uppercase", variable=var_upper).pack(pady=2)
tk.Checkbutton(root, text="Lowercase", variable=var_lower).pack(pady=2)
tk.Checkbutton(root, text="Digits", variable=var_digits).pack(pady=2)
tk.Checkbutton(root, text="Symbols", variable=var_symbols).pack(pady=2)

tk.Button(root, text="Generate", command=generate, bg="blue", fg="white").pack(pady=15)

entry_pass = tk.Entry(root, font=("Arial", 12))
entry_pass.pack()

tk.Button(root, text="Copy", command=copy).pack(pady=10)

root.mainloop()