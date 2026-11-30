from tkinter import *        
from tkinter import messagebox,ttk
import pymysql

def connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='nexrise',
        database='db1'
    )

def submit():
    fname=Fname.get()
    lname=Lname.get()
    email=Email.get()
    mobile=Mobile.get()
    gender=var1.get()
    day=day_var.get()
    month=month_var.get()
    year=year_var.get()
    password=Password.get()
    confirm_password=Confirm_Password.get()
    if fname=="" or lname=="" or email=="" or mobile=="" or gender==0 or day=="" or month=="" or year=="" or password=="" or confirm_password=="":
        messagebox.showerror("Error","All fields are required")
    else:
        mydb=connection()
        cursor=mydb.cursor()
        cursor.execute("INSERT INTO registratiorpage (Firstname,Lastname,Email,Moblie,Gender,dob,password,Confirmpassword) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",(Fname,Lname,Email,mobile,gender,f"{year}-{month}-{day}",password,confirm_password))
        mydb.commit()
        messagebox.showinfo("Success","Data inserted successfully")

root=Tk()
root.geometry("800x700+350+50")
root.title("registration form")
root.resizable(False,False)

root['bg']="violet"

Label(root,text="Registration Form",font=("arial","40"),fg="red",bg="violet").pack()
Label(root,text="First Name",font=("arial","20"),fg="black",bg="violet").place(x=20,y=80)
Fname=Entry(root,font=("arial","20"),fg="black",width="12")
Fname.place(x=160,y=80)

Label(root,text="Last Name",font=("arial","20"),fg="black",bg="violet").place(x=400,y=80)
Lname=Entry(root,font=("arial","20"),fg="black",width="12")
Lname.place(x=540,y=80)

Label(root,text="Email",font=("arial","20"),fg="black",bg="violet").place(x=20,y=140)
Email=Entry(root,font=("arial","20"),fg="black",width="30")
Email.place(x=160,y=140)

country_code=StringVar(value="+91")

Label(root,text="Mobile",font=("arial","20"),fg="black",bg="violet").place(x=20,y=200)
m1=ttk.Combobox(root,textvariable=country_code,width=5,state="readonly",font=("arial","20"))
m1['values']=("-","+91","+1","+49")
m1.place(x=200,y=200)
Mobile=Entry(root,font=("arial","20"),fg="black",width="21")
Mobile.place(x=300,y=200)

var1=IntVar()

Label(root,text="Gender",font=("arial","20"),fg="black",bg="violet").place(x=20,y=260)
r1=Radiobutton(root,text="Male",font=("arial","20"),fg="black",bg="violet",variable=var1,value=1)
r1.place(x=300,y=260)
r2=Radiobutton(root,text="Female",font=("arial","20"),fg="black",bg="violet",variable=var1,value=2)
r2.place(x=500,y=260)

day_var=StringVar(value="12")
month_var=StringVar(value="12")
year_var=StringVar()
Label(root,text="Date Of Birth",font=("arial","20"),fg="black",bg="violet").place(x=20,y=320)
day_combo=ttk.Combobox(root,textvariable=day_var,font=("arial","20"),width=5,state="readonly")
day_combo['values']=[i for i in list(range(1,32))]
day_combo.place(x=200,y=320)

month_combo=ttk.Combobox(root,textvariable=month_var,font=("arial","20"),width=5,state="readonly")
month_combo['values']=[i for i in list(range(1,13))]
month_combo.place(x=300,y=320)

year_combo=ttk.Combobox(root,textvariable=year_var,font=("arial","20"),width=5,state="readonly")
year_combo['values']=[i for i in list(range(2000,2027))]
year_combo.place(x=400,y=320)

Label(root,text="Password",font=("arial","20"),fg="black",bg="violet").place(x=20,y=380)
Password=Entry(root,font=("arial","20"),fg="black",width="38")
Password.place(x=160,y=380)

Label(root,text="Password Must be atleast 8 characters long",font=("arial","10"),fg="black",bg="violet").place(x=160,y=420)

Label(root,text="Confirm Password",font=("arial","20"),fg="black",bg="violet").place(x=20,y=460)
Confirm_Password=Entry(root,font=("arial","20"),fg="black",width="38")
Confirm_Password.place(x=280,y=460)

Button(root,text="Submit",font=("arial","30"),fg="black",bg="red",command=submit).place(x=70,y=530)
Button(root,text="Read",font=("arial","30"),fg="black",bg="red").place(x=250,y=530)
Button(root,text="Update",font=("arial","30"),fg="black",bg="red").place(x=400,y=530)
Button(root,text="Delete",font=("arial","30"),fg="black",bg="red").place(x=600,y=530)

root.mainloop()