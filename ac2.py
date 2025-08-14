from tkinter import *
from datetime import date

root = Tk()
root.configure(bg='#0e335f')
root.geometry('500x500')
root.title('get started with widgets')

lbl = Label(text='Hey there!', fg='#f6f2ef', bg='#9bafc7', height = 1, width = 500)
name_lbl = Label(text='Full name: ', fg='#f6f2ef', bg='#0e335d')
name_entry = Entry(fg='#f6f2ef', bg="#0F0F0F")
text_box = Text(height=3, bg="#0e335f")

def display():

    name = name_entry.get()

    global message
    message = "Welcome to the application!\n The time is: "
    greet = f"Hello! {name}\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

btn = Button(text='begin!', fg='#f6f2ef', bg='#fed69b', command=display, height=1)

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()
