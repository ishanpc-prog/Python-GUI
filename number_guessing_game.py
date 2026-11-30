from tkinter import *
import tkinter.messagebox
import random
import math

window = Tk()
window.geometry("350x300")
window.title("Number Guessing Game")
window.config(background="black")

number_pick = random.randint(1,20)

def acknoledged_message():
    name = str(entry_1.get())
    tkinter.messagebox.showinfo("Name","Hello " + str(name) + ". Guess a number between 1 and 20.")

label_1 = Label(window,text="Welcome to our game!",fg="white",bg="black")
label_1.place(x=112,y=15)
label_2 = Label(window,text="What is your name?",fg="white",bg="black")
label_2.place(x=25,y=65)
entry_1 = Entry(window,width=20)
entry_1.place(x=25,y=90)
label_3 = Label(window,text="Guess the number:",fg="white",bg="black")
label_3.place(x=25,y=140)
entry_2 = Entry(window,width=20)
entry_2.place(x=25,y=165)
button_1 = Button(window,text="Enter",bg="green",command=acknoledged_message)
button_1.place(x=165,y=90)
button_2 = Button(window,text="Enter",bg="green")
button_2.place(x=165,y=165)

window.mainloop()