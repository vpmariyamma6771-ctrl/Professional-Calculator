import tkinter as tk

root = tk.Tk()
root.title("Professional Calculator")
root.geometry("360x520")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

expression = ""

display = tk.Entry(
    root,
    font=("Segoe UI", 28),
    bg="#000000",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.pack(fill="both", padx=15, pady=15, ipady=20)

def press(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        display.delete(0, tk.END)
        display.insert(tk.END, result)
        expression = result
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

buttons = [
    ["C","/","%","⌫"],
    ["1","2","3","*"],
    ["4","5","6","-"],
    ["7","8","9","+"],
    ["0","00",".","="]
]

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True, fill="both", padx=10, pady=10)

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            cmd = equal
            color = "#0084FF"
        elif text == "C":
            cmd = clear
            color = "#ff0800"
        elif text == "⌫":
            def backspace():
                global expression
                expression = expression[:-1]
                display.delete(0, tk.END)
                display.insert(tk.END, expression)
            cmd = backspace
            color = "#444444"
        elif text in ["+","-","*","/","%"]:
            cmd = lambda t=text: press(t)
            color = "#0a84ff"
        else:
            cmd = lambda t=text: press(t)
            color = "#333333"

        tk.Button(
            frame,
            text=text,
            command=cmd,
            font=("Segoe UI", 18, "bold"),
            bg=color,
            fg="white",
            activebackground="#666666",
            activeforeground="white",
            bd=0
        ).grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

for i in range(5):
    frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

root.mainloop()