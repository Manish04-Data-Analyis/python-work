from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("500x500+300+50")
root.title("Calculator")
root.resizable(False,False)

def numbtn(num):
    value=e.get()
    e.delete(0,END)
    e.insert(0,str(value)+str(num))

def add():
    global add_val,oper
    add_val=e.get()
    e.delete(0,END)
    oper="+"

def sub():
    global sub_val,oper
    sub_val=e.get()
    e.delete(0,END)
    oper="-"

def mul():
    global mul_val,oper
    mul_val=e.get()
    e.delete(0,END)
    oper="*"

def div():
    global div_val,oper
    div_val=e.get()
    e.delete(0,END)
    oper="/"

def mod():
    global mod_val,oper
    mod_val=e.get()
    e.delete(0,END)
    oper="%"

def equal():
    second=e.get()
    e.delete(0,END)
    if oper=="+":
        e.insert(0,int(add_val)+int(second))
    elif oper=="-":
        e.insert(0,int(sub_val)-int(second))
    elif oper=="*":
        e.insert(0,int(mul_val)*int(second))
    elif oper=="/":
        e.insert(0,int(div_val)/int(second))
    elif oper=="%":
        e.insert(0,int(mod_val)%int(second))

def clear():
    e.delete(0,END)

def dell():
    value=e.get()
    if value:
        e.delete(len(value)-1)

e=Entry(root,font=("arial",30),fg="green",width=14,border=2)
e.place(x=70,y=40)

Button(root,text="del",font=("arial",20),fg="red", width=3,border=3,command=dell).place(x=90,y=100)
Button(root,text="clr",font=("arial",20),fg="black", width=3,border=3,command=clear).place(x=170,y=100)
Button(root,text="%",font=("arial",20),fg="black", width=3,border=3,command=mod).place(x=240,y=100)
Button(root,text="/",font=("arial",20),fg="blue", width=3,border=3,command=div).place(x=320,y=100)

Button(root,text="7",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('7')).place(x=90,y=180)
Button(root,text="8",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('8')).place(x=170,y=180)
Button(root,text="9",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('9')).place(x=240,y=180)
Button(root,text="*",font=("arial",20),fg="orange", width=3,border=3,command=mul).place(x=320,y=180)

Button(root,text="4",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('4')).place(x=90,y=260)
Button(root,text="5",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('5')).place(x=170,y=260)
Button(root,text="6",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('6')).place(x=240,y=260)
Button(root,text="-",font=("arial",20),fg="grey", width=3,border=3,command=sub).place(x=320,y=260)

Button(root,text="1",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('1')).place(x=90,y=340)
Button(root,text="2",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('2')).place(x=170,y=340)
Button(root,text="3",font=("arial",20),fg="black", width=3,border=3,command=lambda:numbtn('3')).place(x=240,y=340)
Button(root,text="+",font=("arial",20),fg="black", width=3,border=3,command=add).place(x=320,y=340)

Button(root,text="0",font=("arial",20),fg="black", width=6,border=3,command=lambda:numbtn('0')).place(x=90,y=420)
Button(root,text="=",font=("arial",20),fg="blue", width=6,border=3,command=equal).place(x=250,y=420)

root.mainloop()