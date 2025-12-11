import tkinter as tk
from tkinter import *
from tkinter import ttk

def addPunto():
    cnt.set(int(cnt.get()) + 1)

def removePunto():
    cnt.set(int(cnt.get()) - 1)

def reset():
    cnt.set(0)

root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()

cnt = tk.StringVar(value="0")

ttk.Label(frm, text="Contador").grid(column=2, row=0)
ttk.Label(frm, textvariable=cnt).grid(column=2, row=1)
ttk.Button(frm, text="Agregar", command=addPunto).grid(column=1, row=2)
ttk.Button(frm, text="Quitar", command=removePunto).grid(column=2, row=2)
ttk.Button(frm, text="Reset", command=reset).grid(column=3, row=2)
root.mainloop()


