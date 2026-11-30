# from tkinter import *           
# from tkinter import messagebox,ttk

# root=Tk()
# root.geometry("800x700+350+50")
# root.title("registration form")
# root.resizable(False,False)

# root['bg']="grey"

# Label(root,text="Registration Form",font=("arial","30"),fg="red",bg="grey").pack()
# Label(root,text="First Name",font=("arial","20"),fg="black",bg="grey").place(x=20,y=80)
# Name=Entry(root,font=("arial","20"),fg="black",width="12")
# Name.place(x=160,y=80)
# Label(root,text="Last Name",font=("arial","20"),fg="black",bg="grey").place(x=400,y=80)
# Name=Entry(root,font=("arial","20"),fg="black",width="12")
# Name.place(x=540,y=80)

# Label(root,text="Email",font=("arial","20"),fg="black",bg="grey").place(x=20,y=140)
# Email=Entry(root,font=("arial","20"),fg="black",width="30")
# Email.place(x=160,y=140)

# country_code=StringVar(value='+91')

# Label(root,text="Mobile",font=("arial","20"),fg="black",bg="grey").place(x=20,y=200)
# m1=ttk.Combobox(root,textvariable=country_code,width=5,state="readonly",font=("arial","20"))
# m1['values']=("+91","+1","+49")
# m1.place(x=200,y=200)
# Mobile=Entry(root,font=("arial","20"),fg="black",width="21")
# Mobile.place(x=300,y=200)

# var1=IntVar()

# Label(root,text="Gender",font=("arial","20"),fg="black",bg="grey").place(x=20,y=260)
# r1=Radiobutton(root,text="Male",font=("arial","20"),fg="black",bg="grey",variable=var1,value=1)
# r1.place(x=300,y=260)
# r2=Radiobutton(root,text="Female",font=("arial","20"),fg="black",bg="grey",variable=var1,value=2)
# r2.place(x=500,y=260)

# day_var=StringVar(value="12")
# month_var=StringVar(value="12")
# year_var=StringVar()
# Label(root,text="Date Of Birth",font=("arial","20"),fg="black",bg="grey").place(x=20,y=320)
# day_combo=ttk.Combobox(root,textvariable=day_var,font=("arial","20"),width=5,state="readonly")
# day_combo['values']=list(range(1,32))
# day_combo.place(x=200,y=320)

# month_combo=ttk.Combobox(root,textvariable=month_var,font=("arial","20"),width=5,state="readonly")
# month_combo['values']=list(range(1,13))
# month_combo.place(x=300,y=320)
# year_combo=ttk.Combobox(root,textvariable=year_var,font=("arial","20"),width=5,state="readonly")
# year_combo['values']=list(range(2000,2027))
# year_combo.place(x=400,y=320)

# Label(root,text="Password",font=("arial","20"),fg="black",bg="grey").place(x=20,y=380)
# Password=Entry(root,font=("arial","20"),fg="black",width="38",show="*")
# Password.place(x=160,y=380)

# Label(root,text="Password Must be atleast 8 characters long",font=("arial","10"),fg="black",bg="grey").place(x=160,y=420)

# Label(root,text="Confirm Password",font=("arial","20"),fg="black",bg="grey").place(x=20,y=460)
# Password=Entry(root,font=("arial","20"),fg="black",width="30",show="*")
# Password.place(x=280,y=460)

# Button(root,text="Submit",font=("arial","30"),fg="black",bg="red",width="15").place(x=300,y=530)

# root.mainloop()

# import pymysql 

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise'
# )
# cursor=mydb.cursor()
# a="create database db4"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")

import pymysql

mydb=pymysql.connect(
    host='localhost',
    user='root',
    password='nexrise',
    database='db4'
)
cursor=mydb.cursor()
a="create table student(full name varchar(20),last name varchar(20),email varchar(30))"
cursor.execute(a)
mydb.commit()
cursor.close()
print("done")
