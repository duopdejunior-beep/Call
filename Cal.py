import tkinter as tk
from idlelib.editor import darwin

calculation = ""

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete(1.0, "end")
    text_result.insert(1.0, calculation)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def clear_filed():
    pass

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def evaluate_calculator():
    global calculation
    try:

        calculation = str(eval(calculation))
        text_result.delete(1.0, "end")
        text_result.insert(1.0, calculation)
    except:
        clear_filed()
        text_result.insert(1.0, "Error")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def clear_field():
    global calculation
    calculation = ""
    text_result.delete(1.0, "end")

root = tk.Tk()
root.geometry("320x380")
root.resizable(False, False,)
root.title("My Calculator")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

text_result = tk.Text(root, height=2, width=16, font=("Arial", 24,),bd=20,insertwidth=4, bg="powder blue")
text_result.grid(columnspan=8,padx=5,pady=30,sticky=tk.NSEW)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_1 = tk.Button(root, text="1", command= lambda:add_to_calculation(1), width=5, font=("Arial", 14,),bg="sky blue")
btn_1.grid(row=2, column=1, sticky="NWES")
btn_2 = tk.Button(root, text="2", command= lambda: add_to_calculation(2), width=5, font=("Arial", 14),bg="sky blue")
btn_2.grid(row=2, column=2, sticky="NWES")
btn_3 = tk.Button(root, text="3", command= lambda: add_to_calculation(3), width=5, font=("Arial", 14),bg="sky blue")
btn_3.grid(row=2, column=3, sticky="NWES")

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_4 = tk.Button(root, text="4", command= lambda: add_to_calculation(4), width=5, font=("Arial", 14),bg="lightgreen")
btn_4.grid(row=3, column=1, sticky="NWES")
btn_5 = tk.Button(root, text="5", command= lambda: add_to_calculation(5), width=5, font=("Arial", 14),bg="lightgreen")
btn_5.grid(row=3, column=2, sticky="NWES")
btn_6 = tk.Button(root, text="6", command= lambda: add_to_calculation(6), width=5, font=("Arial", 14),bg="lightgreen")
btn_6.grid(row=3, column=3, sticky="NWES")
btn_7 = tk.Button(root, text="7", command= lambda: add_to_calculation(7), width=5, font=("Arial", 14),bg="lightgreen")
btn_7.grid(row=4, column=1, sticky="NWES")
btn_8 = tk.Button(root, text="8", command= lambda: add_to_calculation(8), width=5, font=("Arial", 14),bg="lightgreen")
btn_8.grid(row=4, column=2, sticky="NWES")
btn_9 = tk.Button(root, text="9", command= lambda: add_to_calculation(9), width=5, font=("Arial", 14),bg="lightgreen")
btn_9.grid(row=4, column=3, sticky="NWES")
btn_0 = tk.Button(root, text="0", command= lambda: add_to_calculation(0), width=5, font=("Arial", 14),bg="lightgreen")
btn_0.grid(row=5, column=2, sticky="NWES")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_plus = tk.Button(root, text="+", command= lambda: add_to_calculation('+'), width=5, font=("Arial", 14),bg="crimson")
btn_plus.grid(row=2, column=4, sticky="NWES")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_sub = tk.Button(root, text="-", command= lambda: add_to_calculation('-'), width=5, font=("Arial", 14),bg="lightgray")
btn_sub.grid(row=3, column=4, sticky="NWES")
btn_div = tk.Button(root, text="/", command= lambda: add_to_calculation('/'), width=5, font=("Arial", 14),bg="lightgray")
btn_div.grid(row=4, column=4, sticky="NWES")
btn_mult = tk.Button(root, text="x", command= lambda: add_to_calculation('*'), width=5, font=("Arial", 14),bg="lightgray")
btn_mult.grid(row=5, column=4, sticky="NWES")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_open = tk.Button(root, text="(", command= lambda: add_to_calculation('('), width=5, font=("Arial", 14),bg="darkcyan")
btn_open.grid(row=5, column=1, sticky="NWES")
btn_close = tk.Button(root, text=")", command= lambda: add_to_calculation(')'), width=5, font=("Arial", 14),bg="darkcyan")
btn_close.grid(row=5, column=3, sticky="NWES")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_clear = tk.Button(root, text="C", command= clear_field, width=5, font=("Arial", 14),bg="lightgreen")
btn_clear.grid(row=6, column=2, sticky="NWES")

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

btn_Equal = tk.Button(root, text="=", command= evaluate_calculator, width=5, font=("Arial", 14),bg="sky blue")
btn_Equal.grid(row=6, column=3, columnspan=2, sticky="NWES")
btn_Dot = tk.Button(root, text=".", command=lambda: add_to_calculation("."), width=5, font=("Arial", 14),bg="sky blue")
btn_Dot.grid(row=6, column=1, sticky="NWES")


root.mainloop()