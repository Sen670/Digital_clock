from tkinter import * 
from tkinter.ttk import *
from time import strftime
root = Tk()
root.geometry("500x500")
root.configure(bg="lightblue")

label1 = Label(root,text="Digital clock",font=("Ariel",25,"bold"))
label1.place(x=150,y=10)

def Clock():
    time_format = strftime("%I:%M:%S:%p:%Y")
    timelabel.config(text=time_format)
    timelabel.after(1000,Clock)

timelabel = Label(root,font=("Ariel",40,"bold"),background="black",foreground="yellow")
timelabel.place(x=30,y=100)
Clock()

label2 = Label(root,text="Digital calendar",font=("Ariel",25,"bold"))
label2.place(x=120,y=225)

def Calendar():
    calendar_format = strftime("%A:%B:%d")
    calendarlabel.config(text=calendar_format)
    
calendarlabel = Label(root,font=("Ariel",30,"bold"),background="black",foreground="red")
calendarlabel.place(x=30,y=300)
Calendar()

root.mainloop()