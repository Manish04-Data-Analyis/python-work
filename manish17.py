from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("500x500+300+50")
root.title("Calculator")
root.resizable(False,False)

e=Entry(root,font=("arial",30),fg="blue",width=14,border=2)
e.place(x=80,y=40)

def numbtn(num):
    value=e.get()
    e.delete(0,END)
    e.insert(0,str(value)+str(num))

def clear():
    e.delete(0,END)

Button(root,text="1",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('1')).place(x=90,y=100)
Button(root,text="2",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('2')).place(x=170,y=100)
Button(root,text="3",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('3')).place(x=240,y=100)
Button(root,text="4",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('4')).place(x=320,y=100)

Button(root,text="5",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('5')).place(x=90,y=180)
Button(root,text="6",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('6')).place(x=170,y=180)
Button(root,text="7",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('7')).place(x=240,y=180)
Button(root,text="8",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('8')).place(x=320,y=180)

Button(root,text="9",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('9')).place(x=90,y=260)
Button(root,text="0",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('0')).place(x=170,y=260)
Button(root,text="USD",font=("arial",20),fg="black", width=3,border=3).place(x=240,y=260)
Button(root,text="AUD",font=("arial",20),fg="black", width=3,border=3).place(x=320,y=260)

Button(root,text="JPY",font=("arial",20),fg="black", width=3,border=3).place(x=90,y=340)
Button(root,text="EUR",font=("arial",20),fg="black", width=3,border=3).place(x=170,y=340)
Button(root,text="RUB",font=("arial",20),fg="black", width=3,border=3).place(x=240,y=340)
Button(root,text="AED",font=("arial",20),fg="black", width=3,border=3).place(x=320,y=340)

Button(root,text="clr",font=("arial",25),fg="red", width=6,border=3,command=clear).place(x=90,y=420)
Button(root,text="=",font=("arial",25),fg="red", width=6,border=3).place(x=250,y=420)

root.mainloop() 