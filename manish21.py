### Bill
from tkinter import *
from tkinter import messagebox

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

import os


def login():
    user = username.get()
    code = password.get()

    if user == "" and code == "":
        messagebox.showerror("invalid", "Blank not allowed")
    elif user == "":
        messagebox.showerror("invalid", "Please enter username")
    elif code == "":
        messagebox.showerror("invalid", "Please enter password")
    elif user != "Manish":
        messagebox.showerror("invalid", "Invalid username")
    elif code != "OPBRO":
        messagebox.showerror("invalid", "Invalid password")
    else:
        open_bill_window()


def open_bill_window():
    root = Toplevel(screen)
    root.title("Bill")
    root.geometry("1000x560")
    root.configure(bg="#d7dae2")
    root.resizable(False, False)

    Label(root, text="BILL MANAGEMENT", bg="black", fg="white",
          font=("calibri", 33), width=300, height=2).pack()

    # ── MENU CARD (left) ──────────────────────────────────────────────
    f = Frame(root, bg="lightgreen", highlightbackground="black",
              highlightthickness=2, width=300, height=370)
    f.place(x=10, y=80)

    Label(f, text="Menu", font=("Gabriola", 40, "bold"),
          fg="black", bg="lightgreen").place(x=80, y=0)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Dosa.........Rs.60/plate",  fg="black", bg="lightgreen").place(x=10, y=80)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Cookies......Rs.40/plate",  fg="black", bg="lightgreen").place(x=10, y=110)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Tea..........Rs.10/cup",    fg="black", bg="lightgreen").place(x=10, y=140)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Coffee.......Rs.30/cup",    fg="black", bg="lightgreen").place(x=10, y=170)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Juice........Rs.25/glass",  fg="black", bg="lightgreen").place(x=10, y=200)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Pancakes.....Rs.20/pack",   fg="black", bg="lightgreen").place(x=10, y=230)
    Label(f, font=("Lucida calligraphy", 15, "bold"),
          text="Eggs.........Rs.8/egg",     fg="black", bg="lightgreen").place(x=10, y=260)

    # ── BILL PANEL (right) ────────────────────────────────────────────
    f2 = Frame(root, bg="lightyellow", highlightbackground="black",
               highlightthickness=1, width=300, height=370)
    f2.place(x=690, y=80)
    f2.pack_propagate(False)

    Label(f2, text="BILL", font=("calibri", 20),
          bg="lightyellow").place(x=120, y=10)
    Label(f2, font=("aria", 20, "bold"), text="Total", width=16,
          fg="lightyellow", bg="black").place(x=0, y=50)

    Total_bill = StringVar()
    entry_total = Entry(f2, font=("aria", 20, "bold"),
                        textvariable=Total_bill, bd=6, width=15, bg="lightgreen")
    entry_total.place(x=20, y=100)

    # ── INPUT FRAME (centre) ──────────────────────────────────────────
    f1 = Frame(root, bd=5, height=420, width=320, relief=RAISED, bg="#d7dae2")
    f1.place(x=330, y=80)          # FIX: use .place() instead of .pack()
    f1.pack_propagate(False)

    dosa     = StringVar()
    cookies  = StringVar()
    Tea      = StringVar()
    coffee   = StringVar()
    juice    = StringVar()
    pancakes = StringVar()
    eggs     = StringVar()

    items = ["Dosa", "Cookies", "Tea", "Coffee", "Juice", "Pancakes", "Eggs"]
    vars_ = [dosa, cookies, Tea, coffee, juice, pancakes, eggs]
    entries = []

    for i, (name, var) in enumerate(zip(items, vars_), start=1):
        Label(f1, font=("aria", 18, "bold"), text=name,
              width=10, fg="blue4", bg="#d7dae2").grid(row=i, column=0, pady=2)
        e = Entry(f1, font=("aria", 18, "bold"), textvariable=var,
                  bd=6, width=8, bg="lightpink")
        e.grid(row=i, column=1, pady=2)
        entries.append(e)

    # ── RESET ─────────────────────────────────────────────────────────
    def Reset():
        for e in entries:
            e.delete(0, END)
        Total_bill.set("")

    # ── TOTAL ─────────────────────────────────────────────────────────
    def Total():
        prices = [60, 40, 10, 30, 25, 20, 8]

        def safe_int(v):
            try:
                return max(0, int(v.get()))
            except ValueError:
                return 0

        amounts = [safe_int(v) for v in vars_]
        totalcost = sum(p * a for p, a in zip(prices, amounts))
        Total_bill.set(f"Rs. {totalcost:.2f}")   # FIX: set a proper string, not a tuple

    # ── BUTTONS ───────────────────────────────────────────────────────
    btn_style = dict(bd=5, fg="black", bg="lightblue",
                     font=("ariel", 16, "bold"), width=10)
    Button(f1, text="Reset", command=Reset, **btn_style).grid(row=9, column=0, pady=8)
    Button(f1, text="Total", command=Total, **btn_style).grid(row=9, column=1, pady=8)


def main_screen():
    global screen, username, password

    screen = Tk()
    screen.geometry("1000x500+200+100")
    screen.configure(bg="#d7dae2")
    screen.title("Login System")

    # Safe icon loading
    if PIL_AVAILABLE and os.path.exists("Image.jpg"):
        try:
            image_icon = Image.open("Image.jpg")
            new_img = ImageTk.PhotoImage(image_icon)
            screen.iconphoto(False, new_img)
        except Exception:
            pass   # FIX: don't crash if image is missing or corrupt

    Label(screen, text="Login System", font=("arial", 50, "bold"),
          fg="black", bg="#d7dae2").pack(pady=20)

    bordercolor = Frame(screen, bg="black", width=800, height=400)
    bordercolor.pack()

    mainframe = Frame(bordercolor, bg="#d7dae2", width=700, height=300)
    mainframe.pack(padx=20, pady=20)

    Label(mainframe, text="Username", font=("arial", 30, "bold"),
          bg="#d7dae2").place(x=100, y=50)
    Label(mainframe, text="Password", font=("arial", 30, "bold"),
          bg="#d7dae2").place(x=100, y=150)

    username = StringVar()
    password = StringVar()

    entry_username = Entry(mainframe, textvariable=username, width=12,
                           bd=2, font=("arial", 30))
    entry_username.place(x=400, y=50)

    entry_password = Entry(mainframe, textvariable=password, width=12,
                           bd=2, font=("arial", 30), show="*")
    entry_password.place(x=400, y=150)

    def reset():
        entry_username.delete(0, END)
        entry_password.delete(0, END)

    Button(mainframe, text="Login", height=2, width=23,
           bg="#ed3833", fg="white", bd=0, command=login).place(x=100, y=250)
    Button(mainframe, text="Reset", height=2, width=23,
           bg="#1089ff", fg="white", bd=0, command=reset).place(x=300, y=250)
    Button(mainframe, text="Exit",  height=2, width=23,
           bg="#00bd56", fg="white", bd=0, command=screen.destroy).place(x=500, y=250)

    screen.mainloop()


main_screen()