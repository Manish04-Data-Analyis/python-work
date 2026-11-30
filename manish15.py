from tkinter import *
from tkinter import messagebox
from datetime import date

root=Tk()
root.geometry("700x700+300+10")
root.title("Age calculater")

Label(root,text="Age Calculater",font=("impact",30),fg="green").pack()

Label(root,text="Enter name:",font=("impact",30),fg="green").place(x=50,y=100)
Label(root,text="Enter year",font=("impact",30),fg="green").place(x=50,y=200)
Label(root,text="Enter month",font=("impact",30),fg="green").place(x=50,y=300)
Label(root,text="Enter day",font=("impact",30),fg="green").place(x=50,y=400)

nameEntry=Entry(root,font=("impact",30),fg="green",width=18,border=2)
nameEntry.place(x=280,y=100)
yearEntry=Entry(root,font=("impact",30),fg="green",width=18,border=2)
yearEntry.place(x=280,y=200)
monthEntry=Entry(root,font=("impact",30),fg="green",width=18,border=2)
monthEntry.place(x=280,y=300)
dayEntry=Entry(root,font=("impact",30),fg="green",width=18,border=2)
dayEntry.place(x=280,y=400)

def calculate_age():
    today=date.today()
    birthdate=date(int(yearEntry.get()),int(monthEntry.get()),int(dayEntry.get()))
    age=today.year-birthdate.year-((today.month,today.day)<(birthdate.month,birthdate.day))
    messagebox.showinfo("INFORMATION",f"{nameEntry.get()} your age is {age}")
    Label(root,text=f"{nameEntry.get()} your age is {age}",font=("impact",30),fg="red").place(x=150,y=600)

Button(root,text="calculate Age",font=("impact",20),fg="green",command=calculate_age).place(x=200,y=500)

root.mainloop()






