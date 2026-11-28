from tkinter import *
from logic import Reset, Total

root = Tk()
root.title("Bill Management")
root.geometry("1000x500")
root.resizable(False, False)

Label(
    text="Bill Management", bg="lightblue", fg="white", font=("calibri", 33), width=300, height=2
).pack()

# MENU CARD
f = Frame(
    root, bg="#cef5de", highlightbackground="black", highlightthickness=1, width=300, height=370
)
f.place(x=10, y=118)
Label(f, text="Menu", font=("Gabriola", 40, "bold"), fg="black", bg="#cef5de").place(x=80, y=0)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Koshary.......EGP.40/plate",
    fg="black",
    bg="#cef5de",
).place(x=10, y=80)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Kofa..........EGP.100/plate",
    fg="black",
    bg="#cef5de",
).place(x=10, y=110)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Pancakes......EGP.55/plate",
    fg="black",
    bg="#cef5de",
).place(x=10, y=140)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Cookies.......EGP.35/plate",
    fg="black",
    bg="#cef5de",
).place(x=10, y=170)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Tea...........EGP.10/cup",
    fg="black",
    bg="#cef5de",
).place(x=10, y=200)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Coffee........EGP.25/cup",
    fg="black",
    bg="#cef5de",
).place(x=10, y=230)
Label(
    f,
    font=("Lucida Calligraphy", 15, "bold"),
    text="Juice.........EGP.35/glass",
    fg="black",
    bg="#cef5de",
).place(x=10, y=260)

# BILL
f2 = Frame(
    root, bg="lightyellow", highlightbackground="black", highlightthickness=1, width=300, height=370
)
f2.place(x=690, y=118)

Bill = Label(f2, text="Bill", font=("calibri", 20), bg="lightyellow")
Bill.place(x=120, y=10)

# ENTRY WORK
f1 = Frame(root, height=370, width=300, bd=5, relief=RAISED)
f1.pack()
koshary = StringVar()
kofta = StringVar()
pancakes = StringVar()
cookies = StringVar()
tea = StringVar()
coffee = StringVar()
juice = StringVar()

# Label
lbl_koshary = Label(f1, font=("aria", 20, "bold"), text="Koshary", width=12, fg="blue4")
lbl_kofta = Label(f1, font=("aria", 20, "bold"), text="Kofta", width=12, fg="blue4")
lbl_pancakes = Label(f1, font=("aria", 20, "bold"), text="Pancakes", width=12, fg="blue4")
lbl_cookies = Label(f1, font=("aria", 20, "bold"), text="Cookies", width=12, fg="blue4")
lbl_tea = Label(f1, font=("aria", 20, "bold"), text="Tee", width=12, fg="blue4")
lbl_coffee = Label(f1, font=("aria", 20, "bold"), text="Coffee", width=12, fg="blue4")
lbl_juice = Label(f1, font=("aria", 20, "bold"), text="Juice", width=12, fg="blue4")
lbl_koshary.grid(row=1, column=0)
lbl_kofta.grid(row=2, column=0)
lbl_pancakes.grid(row=3, column=0)
lbl_cookies.grid(row=4, column=0)
lbl_tea.grid(row=5, column=0)
lbl_coffee.grid(row=6, column=0)
lbl_juice.grid(row=7, column=0)

# ENTRY
entry_koshary = Entry(f1, font=("aria", 20, "bold"), textvariable=koshary, bd=6, width=8, bg="#e6e4da")
entry_kofta = Entry(f1, font=("aria", 20, "bold"), textvariable=kofta, bd=6, width=8, bg="#e6e4da")
entry_pancakes = Entry(f1, font=("aria", 20, "bold"), textvariable=pancakes, bd=6, width=8, bg="#e6e4da")
entry_cookies = Entry(f1, font=("aria", 20, "bold"), textvariable=cookies, bd=6, width=8, bg="#e6e4da")
entry_tea = Entry(f1, font=("aria", 20, "bold"), textvariable=tea, bd=6, width=8, bg="#e6e4da")
entry_coffee = Entry(f1, font=("aria", 20, "bold"), textvariable=coffee, bd=6, width=8, bg="#e6e4da")
entry_juice = Entry(f1, font=("aria", 20, "bold"), textvariable=juice, bd=6, width=8, bg="#e6e4da")

entry_koshary.grid(row=1, column=1)
entry_kofta.grid(row=2, column=1)
entry_pancakes.grid(row=3, column=1)
entry_cookies.grid(row=4, column=1)
entry_tea.grid(row=5, column=1)
entry_coffee.grid(row=6, column=1)
entry_juice.grid(row=7, column=1)

# BUTTONS
btn_reset = Button(
    f1,
    bd=5,
    fg="black",
    bg="lightblue",
    font=("ariel", 16, "bold"),
    width=10,
    text="Reset",
    command=lambda: Reset(
        entry_koshary,
        entry_kofta,
        entry_pancakes,
        entry_cookies,
        entry_tea,
        entry_coffee,
        entry_juice,
    ),
)
btn_reset.grid(row=8, column=0)

btn_total = Button(
    f1,
    bd=5,
    fg="black",
    bg="lightblue",
    font=("ariel", 16, "bold"),
    width=10,
    text="Total",
    command=lambda: Total(
        koshary,
        kofta,
        pancakes,
        cookies,
        tea,
        coffee,
        juice,
        f2,
    ),
)
btn_total.grid(row=8, column=1)

root.mainloop()