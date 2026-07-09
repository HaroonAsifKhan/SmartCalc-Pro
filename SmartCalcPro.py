
import tkinter as tk
from tkinter import messagebox
import math

last_answer = 0

root = tk.Tk()
root.title("Smart GUI Calculator")
root.geometry("420x620")
root.configure(bg="#1f1f1f")
root.resizable(False, False)

display = tk.Entry(root,font=("Segoe UI",24),justify="right",bg="#2d2d2d",fg="white",insertbackground="white")
display.pack(fill="x",padx=10,pady=10,ipady=10)

history = tk.Listbox(root,height=6,bg="#2b2b2b",fg="white")
history.pack(fill="x",padx=10,pady=(0,10))

def press(v):
    display.insert(tk.END,v)

def clear():
    display.delete(0,tk.END)

def back():
    txt=display.get()
    display.delete(0,tk.END)
    display.insert(0,txt[:-1])

def calc():
    global last_answer
    expr=display.get()
    expr=expr.replace("^","**").replace("Ans",str(last_answer))
    try:
        allowed={
            "__builtins__":None,
            "sqrt":math.sqrt,
            "sin":lambda x: math.sin(math.radians(x)),
            "cos":lambda x: math.cos(math.radians(x)),
            "tan":lambda x: math.tan(math.radians(x)),
            "log":math.log10,
            "pi":math.pi,
            "e":math.e,
            "abs":abs
        }
        ans=eval(expr,allowed,{})
        last_answer=ans
        history.insert(tk.END,f"{expr} = {ans}")
        display.delete(0,tk.END)
        display.insert(0,str(ans))
    except Exception:
        messagebox.showerror("Error","Invalid expression")

buttons=[
("7",0,0),("8",0,1),("9",0,2),("/",0,3),("C",0,4),
("4",1,0),("5",1,1),("6",1,2),("*",1,3),("⌫",1,4),
("1",2,0),("2",2,1),("3",2,2),("-",2,3),("^",2,4),
("0",3,0),(".",3,1),("Ans",3,2),("+",3,3),("=",3,4),
("sqrt(",4,0),("sin(",4,1),("cos(",4,2),("tan(",4,3),("log(",4,4),
("pi",5,0),("e",5,1),("%",5,2)
]

frame=tk.Frame(root,bg="#1f1f1f")
frame.pack(expand=True,fill="both",padx=10,pady=10)

for r in range(6):
    frame.grid_rowconfigure(r,weight=1)
for c in range(5):
    frame.grid_columnconfigure(c,weight=1)

for text,r,c in buttons:
    if text=="=":
        cmd=calc
    elif text=="C":
        cmd=clear
    elif text=="⌫":
        cmd=back
    else:
        cmd=lambda t=text: press(t)
    tk.Button(frame,text=text,command=cmd,font=("Segoe UI",16,"bold"),
              bg="#3a3a3a",fg="white",bd=0).grid(row=r,column=c,sticky="nsew",padx=4,pady=4)

root.mainloop()
