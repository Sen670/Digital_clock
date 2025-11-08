from tkinter import * 
from tkinter.ttk import *
from time import strftime
root = Tk()
root.geometry("500x300")
root.configure(bg="lightblue")

label1 = Label(root,text="Digital clock",font=("Ariel",25,"bold"))
label1.place(x=150,y=10)

def Clock():
    time_format = strftime("%H:%M:%S")
    timelabel.config(text=time_format)
    timelabel.after(1000,Clock)

timelabel = Label(root,font=("Ariel",50,"bold"),background="black",foreground="yellow")
timelabel.place(x=100,y=100)
Clock()



root.mainloop()