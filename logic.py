from tkinter import END, Label, Entry, StringVar


def Reset(
    entry_koshary,
    entry_kofta,
    entry_pancakes,
    entry_cookies,
    entry_tea,
    entry_coffee,
    entry_juice,
):
    entry_koshary.delete(0, END)
    entry_kofta.delete(0, END)
    entry_pancakes.delete(0, END)
    entry_cookies.delete(0, END)
    entry_tea.delete(0, END)
    entry_coffee.delete(0, END)
    entry_juice.delete(0, END)


def Total(
    koshary,
    kofta,
    pancakes,
    cookies,
    tea,
    coffee,
    juice,
    f2,
):
    try:
        a1 = int(koshary.get())
    except:
        a1 = 0

    try:
        a2 = int(kofta.get())
    except:
        a2 = 0

    try:
        a3 = int(pancakes.get())
    except:
        a3 = 0

    try:
        a4 = int(cookies.get())
    except:
        a4 = 0

    try:
        a5 = int(tea.get())
    except:
        a5 = 0

    try:
        a6 = int(coffee.get())
    except:
        a6 = 0

    try:
        a7 = int(juice.get())
    except:
        a7 = 0

    # define cost for each item per quantity
    c1 = a1 * 40
    c2 = a2 * 100
    c3 = a3 * 55
    c4 = a4 * 35
    c5 = a5 * 10
    c6 = a6 * 25
    c7 = a7 * 35

    # Label_total
    lbl_total = Label(
        f2, font=("aria", 20, "bold"), text="Total", width=16, fg="lightyellow", bg="#9e859e"
    )
    lbl_total.place(x=0, y=50)

    # Entry_total
    Total_bill = StringVar()
    entry_total = Entry(
        f2, font=("aria", 20, "bold"), textvariable=Total_bill, bd=6, width=15, bg="#cef5de"
    )
    entry_total.place(x=20, y=100)

    total_cost = c1 + c2 + c3 + c4 + c5 + c6 + c7
    string_bill = "EGP.", str("%.2f" % total_cost)
    Total_bill.set(string_bill)