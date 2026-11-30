### tkinter
## py -m pip install tk


# from tkinter import *
# from tkinter import messagebox

# def submit():
#     messagebox.showinfo("Information","data submitted successfully")

# def cancel():
#     root.quit()   


# root=Tk()
# root.geometry("800x600+300+50")
# root.title("login page")
# root.resizable(False,False)
# # root['bg']="black"
# Label(root,text="login page",font=("times new roman",30,"bold"),fg="black").pack()
# # Label(root,text="login page").place(x=30,y=50)
# # Label(root,text="login page").grid(row=0,column=1)

# Label(root,text="Enter name:",font=("times new roman",30,"bold"),fg="black").place(x=40,y=70)
# name=Entry(root,font=("times new roman",30,"bold"),fg="black")
# name.place(x=300,y=70)

# Label(root,text="Enter course:",font=("times new roman",30,"bold"),fg="black").place(x=40,y=140)
# course=Entry(root,font=("times new roman",30,"bold"),fg="black")
# course.place(x=300,y=140)

# Label(root,text="address:",font=("times new roman",30,"bold"),fg="black").place(x=40,y=210)
# address=Entry(root,font=("times new roman",30,"bold"),fg="black")
# address.place(x=300,y=210)

# Button(root,text="submit",font=("times new roman",30,"bold"),fg="black",command=submit).place(x=200,y=280)
# Button(root,text="cancel",font=("times new roman",30,"bold"),fg="black",command=cancel).place(x=500,y=280)

# root.mainloop() 


## adding by image

# from tkinter import *
# from PIL import Image,ImageTk

# root=Tk()
# root.geometry("800x600+300+50")

# img=Image.open("img.jpg").resize((600,500))
# imgtk=ImageTk.PhotoImage(img)
# Label(root,image=imgtk).pack()


# root.mainloop()