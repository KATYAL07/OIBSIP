import tkinter as tk
from tkinter import messagebox
import datetime

def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        height_cm = float(entry_height.get())
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 2)
        
        if bmi < 18.5:
            category = "Underweight"
            color = "#3498db"
        elif 18.5 <= bmi < 24.9:
            category = "Normal"
            color = "#2ecc71"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
            color = "#f1c40f"
        else:
            category = "Obese"
            color = "#e74c3c"
            
        label_result.config(text=f"BMI: {bmi}", fg=color)
        label_category.config(text=f"Category: {category}", fg=color)
        
        # Saves to history with your signature
        with open("bmi_history.txt", "a") as f:
            f.write(f"Logged by Arnav Katyal: Weight: {weight}, Height: {height_cm}, BMI: {bmi}\n")
        
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")

root = tk.Tk()
root.title("BMI Calculator | Arnav Katyal")  # Personalized Title
root.geometry("350x450")

# Personalized Header
tk.Label(root, text="BMI Calculator", font=("Arial", 18, "bold")).pack(pady=10)
tk.Label(root, text="Dev: Arnav Katyal", font=("Arial", 10, "italic"), fg="gray").pack(pady=5)

tk.Label(root, text="Weight (kg):").pack()
entry_weight = tk.Entry(root)
entry_weight.pack()

tk.Label(root, text="Height (cm):").pack()
entry_height = tk.Entry(root)
entry_height.pack()

tk.Button(root, text="Calculate", command=calculate_bmi, bg="black", fg="white").pack(pady=20)

label_result = tk.Label(root, text="BMI: --", font=("Arial", 14, "bold"))
label_result.pack()

label_category = tk.Label(root, text="Category: --")
label_category.pack()

root.mainloop()