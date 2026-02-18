import tkinter as tk
from tkinter import messagebox
import math

# Function to calculate SI and CI
def calculate():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        # Simple Interest
        si = (p * t * r) / 100

        # Compound Interest (Yearly)
        ci = p * (math.pow((1 + r / 100), t)) - p

        # Display Results
        si_result.config(text=f"Simple Interest: ₹ {si:.2f}")
        ci_result.config(text=f"Compound Interest: ₹ {ci:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")


# Main Window
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x350")
root.resizable(False, False)

# Heading
title = tk.Label(root, text="Simple & Compound Interest Calculator",
                 font=("Arial", 14, "bold"))
title.pack(pady=10)

# Frame
frame = tk.Frame(root)
frame.pack(pady=10)

# Principal
tk.Label(frame, text="Principal Amount (₹):").grid(row=0, column=0, pady=5, sticky="w")
principal_entry = tk.Entry(frame)
principal_entry.grid(row=0, column=1, pady=5)

# Time
tk.Label(frame, text="Time (Years):").grid(row=1, column=0, pady=5, sticky="w")
time_entry = tk.Entry(frame)
time_entry.grid(row=1, column=1, pady=5)

# Rate
tk.Label(frame, text="Rate of Interest (%):").grid(row=2, column=0, pady=5, sticky="w")
rate_entry = tk.Entry(frame)
rate_entry.grid(row=2, column=1, pady=5)

# Button
calculate_btn = tk.Button(root, text="Calculate",
                          command=calculate,
                          bg="blue", fg="white", width=15)
calculate_btn.pack(pady=10)

# Results
si_result = tk.Label(root, text="Simple Interest: ₹ 0.00", font=("Arial", 11))
si_result.pack(pady=5)

ci_result = tk.Label(root, text="Compound Interest: ₹ 0.00", font=("Arial", 11))
ci_result.pack(pady=5)

# Run App
root.mainloop()
