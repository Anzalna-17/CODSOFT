import tkinter as tk

root = tk.Tk()
root.title("CODSOFT Real Calculator")
root.geometry("360x500")
root.resizable(False, False)
root.config(bg="#1C1C1C")

display = tk.Entry(root, font=("Helvetica", 24), borderwidth=0, relief="flat", bg="#000000", fg="#00FF00", justify="right")
display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=20)

def click_button(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

btn_style = {
    "font": ("Helvetica", 18, "bold"),
    "width": 5,
    "height": 2,
    "bd": 1,
    "relief": "raised"
}

button_frame = tk.Frame(root, bg="#1C1C1C")
button_frame.pack()

buttons = [
    ("7","8","9","/"),
    ("4","5","6","*"),
    ("1","2","3","-"),
    ("0",".","=","+")
]

colors = {
    "numbers": "#2E2E2E",
    "operators": "#FF9500",
    "equals": "#34C759",
    "special": "#FF3B30"
}

for row in buttons:
    row_frame = tk.Frame(button_frame, bg="#1C1C1C")
    row_frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == "=":
            action = calculate
            color = colors["equals"]
        elif btn in ["/","*","-","+"]:
            action = lambda x=btn: click_button(x)
            color = colors["operators"]
        else:
            action = lambda x=btn: click_button(x)
            color = colors["numbers"]
        tk.Button(row_frame, text=btn, command=action, bg=color, fg="white", **btn_style).pack(side="left", expand=True, fill="both")

tk.Button(root, text="Clear", command=clear_display, bg=colors["special"], fg="white", **btn_style).pack(fill="both", padx=10, pady=10)

root.mainloop()