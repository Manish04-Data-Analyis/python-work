from tkinter import *
from tkinter import messagebox
import pywhatkit

root=Tk()
root.geometry ("900x700+500+100")
root.title("WP MESSAGE SENDER")
root['bg']="black"
root.resizable(False,False)

def send():
    try:
        pywhatkit.sendwhatmsg(num.get(),msg.get(),int(HourEntry.get()),int(MinuteEntry.get()))
        sts_lbl.config(text="Message send successfully",font=("impact",25),fg="green")
    except Exception as e:
        sts_lbl.config(text=f"Error:{str(e)}",font=("impact",25),fg="red")


Label(root,text="CHAT BLAST",font=("arial",30),fg="green",bg="black").pack()


Label(root,text="Enter the message",font=("arial",20),fg="black").place(x=350,y=70)
msg=Entry(root,font=("arial",20),fg="black")
msg.place(x=350,y=140)

Label(root,text="Enter the phone number",font=("arial",20),fg="black",).place(x=350,y=210)
num=Entry(root,font=("arial",20),fg="black")
num.place(x=350,y=280)

Label(root,text="Hour(24-hour format)",font=("arial",20),fg="white",bg="black").place(x=400,y=350)
HourEntry=Entry(root,font=("arial",20),fg="green",width=10,border=2)
HourEntry.place(x=450,y=420)

Label(root,text="Minute",font=("arial",20),fg="white",bg="black").place(x=480,y=490)
MinuteEntry=Entry(root,font=("arial",20),fg="green",width=10,border=2)
MinuteEntry.place(x=450,y=560)

Button(root,text="Send Message at Time",font=("arial",20),fg="white",bg="green",command=send).place(x=400,y=630)
sts_lbl=Label(root,text="")
sts_lbl.place(x=400,y=700)


root.mainloop()
