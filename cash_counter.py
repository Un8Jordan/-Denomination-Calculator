from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Calculator")
root.configure(bg="light blue")
root.geometry('650x400')

upload = Image.open("download (1).jpg")

upload = upload.resize(300 , 300)
image = ImageTk.PhotoImage(upload)
label = Label(root , image=image, bg="light blue")
label.place(x=200, y=20)

label1 = Label(root, text="Hey User! Welcome to the Denomination Calculator App!", bg="light blue")

label1.place(relx=0.5, y=350, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
        "Alert!", "Do you want to proceed?"
    )
    if MsgBox == 'ok':
        topwin()


button1 = Button(root, text="Get started!", command=msg, bg="grey", fg="white")        
button1.place(x=250, y=350)

def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.geometry('500x300+50+50')
    top.configure(bg="light grey")

    label = Label(top, text="Enter the amount:", bg="light blue")
    entry = Entry(top)
    lbl = Label(top, text="Here are no. of Notes for each denomination", bg="light grey")

    l1 = Label(top, text="1500", bg="light grey")
    l2 = Label(top, text="1000", bg="light grey")
    l3 = Label(top, text="500", bg="light grey")
    l4 = Label(top, text="100", bg="light grey")
    l5 = Label(top, text="10", bg="light grey")
    l6 = Label(top, text="5", bg="light grey")
    l7 = Label(top, text="1", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    t4 = Entry(top)
    t5 = Entry(top)
    t6 = Entry(top)
    t7 = Entry(top)


def calculator():
    try:

        global amount
        amount = int(entry.get())
        note1500 = amount // 1500
        amount %= 1500
        note1000 = amount // 1000
        amount %= 1000
        note500  = amount // 500
        amount %= 500
        note100 = amount // 100
        amount %= 100
        note10 = amount // 10
        amount %= 10
        note5 = amount // 5
        amount %= 5
        note1 = amount // 1
        amount %= 1

        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)
        t4.delete(0, END)
        t5.delete(0, END)
        t6.delete(0, END)
        t7.delete(0, END)


        t1.insert(END, str(note1500))
        t1.insert(END, str(note1000))
        t1.insert(END, str(note500))
        t1.insert(END, str(note100))
        t1.insert(END, str(note10))
        t1.insert(END, str(note5))
        t1.insert(END, str(note1))

    except ValueError:
        messagebox.showerror("Error!!", "Please enter a valid number.")

        btn = Button(top, text="Calculate", command=calculator,bg="brown", fg="white")

        label.place(x=230, y=50        )
        entry.place(x=200, y=80    )
        btn.place(x=240, y=120       )
        lbl.place(x=140, y=170    )

        l1.place(x=180, y=200)
        l2.place(x=180, y=230)
        l3.place(x=180, y=260)
        l4.place(x=180, y=290)
        l5.place(x=180, y=320)
        l6.place(x=180, y=350)
        l7.place(x=180, y=380)


        t1.place(x=270, y=200)
        t2.place(x=270, y=230)
        t3.place(x=270, y=260)
        t4.place(x=270, y=290)
        t5.place(x=270, y=320)
        t6.place(x=270, y=350)
        t7.place(x=270, y=380)       



        top.mainloop()

root.mainloop()        
