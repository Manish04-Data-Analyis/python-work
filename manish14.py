from tkinter import *

root=Tk()
root.geometry("900x600+300+50")
from PIL import Image,ImageTk

img=Image.open("img.jpg").resize((800,500))
imgtk=ImageTk.PhotoImage(img)
Label(root,image=imgtk).place(x=0,y=0)

root.title("registration form")
root.resizable(False,False)
Label(root,text="Form",font=("times new roman",20,"bold"),fg="black").pack()

Label(root,text="Name",font=("times new roman",18,"bold"),fg="black").place(x=40,y=40)
name=Entry(root,font=("times new roman",18,"bold"),fg="black")
name.place(x=300,y=40)

Label(root,text="Course",font=("times new roman",18,"bold"),fg="black").place(x=40,y=80)
course=Entry(root,font=("times new roman",18,"bold"),fg="black")
course.place(x=300,y=80)

Label(root,text="Smester",font=("times new roman",18,"bold"),fg="black").place(x=40,y=120)
address=Entry(root,font=("times new roman",18,"bold"),fg="black")
address.place(x=300,y=120)

Label(root,text="Form no.",font=("times new roman",18,"bold"),fg="black").place(x=40,y=160)
address=Entry(root,font=("times new roman",18,"bold"),fg="black")
address.place(x=300,y=160)

Label(root,text="Contact no.",font=("times new roman",18,"bold"),fg="black").place(x=40,y=200)
address=Entry(root,font=("times new roman",18,"bold"),fg="black")
address.place(x=300,y=200)


Label(root,text="Email id",font=("times new roman",18,"bold"),fg="black").place(x=40,y=240)
address=Entry(root,font=("times new roman",18,"bold"),fg="black")
address.place(x=300,y=240)


Label(root,text="Address",font=("times new roman",18,"bold"),fg="black").place(x=40,y=280)
address=Entry(root,font=("times new roman",18,"bold"),fg="black")
address.place(x=300,y=280)

from tkinter import messagebox

def submit():
    messagebox.showinfo("Information","data submitted successfully")

def cancel():
    root.quit()

Button(root,text="submit",font=("times new roman",20,"bold"),fg="black",bg="red",command=submit).place(x=200,y=320)
Button(root,text="cancel",font=("times new roman",20,"bold"),fg="black",bg="red",command=cancel).place(x=400,y=320)


root.mainloop() 