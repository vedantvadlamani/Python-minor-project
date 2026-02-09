import tkinter as tk
from tkinter import messagebox
import math

# -------------------- BACKEND LOGIC --------------------

def button_click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate_result():
    try:
        expression = display.get()
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        messagebox.showerror("Error", "Invalid Input")
        display.delete(0, tk.END)

def square_root():
    try:
        result = math.sqrt(float(display.get()))
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        messagebox.showerror("Error", "Invalid Input")

def square():
    try:
        result = float(display.get()) ** 2
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        messagebox.showerror("Error", "Invalid Input")

def cube():
    try:
        result = float(display.get()) ** 3
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        messagebox.showerror("Error", "Invalid Input")

def keyboard_input(event):
    key = event.char

    if key in "0123456789+-*/.":
        button_click(key)
    elif key == "\r":
        calculate_result()
    elif key == "\x08":
        backspace()

# -------------------- FRONTEND DESIGN --------------------

root = tk.Tk()
root.title("Advanced Python Calculator")
root.geometry("380x520")
root.resizable(False, False)
root.configure(bg="#2c3e50")

# Display
display = tk.Entry(
    root,
    font=("Arial", 22),
    borderwidth=10,
    relief="flat",
    justify="right",
    bg="#ecf0f1"
)
display.pack(fill="x", padx=10, pady=15)

root.bind("<Key>", keyboard_input)

# Frame for buttons
button_frame = tk.Frame(root, bg="#2c3e50")
button_frame.pack()

# Button style
btn_style = {
    "font": ("Arial", 14, "bold"),
    "width": 5,
    "height": 2,
    "bd": 0
}

buttons = [
    ("7", "#34495e"), ("8", "#34495e"), ("9", "#34495e"), ("/", "#e67e22"),
    ("4", "#34495e"), ("5", "#34495e"), ("6", "#34495e"), ("*", "#e67e22"),
    ("1", "#34495e"), ("2", "#34495e"), ("3", "#34495e"), ("-", "#e67e22"),
    ("0", "#34495e"), (".", "#34495e"), ("=", "#27ae60"), ("+", "#e67e22")
]

row = 0
col = 0

for (text, color) in buttons:
    if text == "=":
        cmd = calculate_result
    else:
        cmd = lambda x=text: button_click(x)

    tk.Button(
        button_frame,
        text=text,
        bg=color,
        fg="white",
        command=cmd,
        **btn_style
    ).grid(row=row, column=col, padx=8, pady=8)

    col += 1
    if col == 4:
        col = 0
        row += 1

# Extra Features Row
extra_frame = tk.Frame(root, bg="#2c3e50")
extra_frame.pack(pady=10)

tk.Button(extra_frame, text="C", bg="#c0392b", fg="white",
          command=clear_display, **btn_style).grid(row=0, column=0, padx=5, pady=5)

tk.Button(extra_frame, text="⌫", bg="#8e44ad", fg="white",
          command=backspace, **btn_style).grid(row=0, column=1, padx=5, pady=5)

tk.Button(extra_frame, text="x²", bg="#16a085", fg="white",
          command=square, **btn_style).grid(row=0, column=2, padx=5, pady=5)

tk.Button(extra_frame, text="x³", bg="#16a085", fg="white",
          command=cube, **btn_style).grid(row=0, column=3, padx=5, pady=5)

tk.Button(extra_frame, text="√x", bg="#16a085", fg="white",
          command=square_root, **btn_style).grid(row=0, column=4, padx=5, pady=5)

# Footer
footer = tk.Label(
    root,
    text="Advanced Calculator - Python Tkinter",
    bg="#2c3e50",
    fg="white",
    font=("Arial", 10)
)
footer.pack(pady=10)

root.mainloop()
