from tkinter import *
import tkinter.messagebox
import random

window = Tk()
window.geometry("325x100")
window.title("Maths Whiz")
window.config(background="black")

num_1 = random.randint(1,10)
num_2 = random.randint(1,10)
product = num_1 * num_2

def strt_infobox():
    tkinter.messagebox.showinfo("Info Box","Hi, my friend. The number pool is between 1 and 10. There will be 2 number selected. Guess the product between those two numbers. Press the orange button to put in your guess.")

def guess_infobox():
    guess = (entry_1.get())
    if int(guess) == int(product):
        tkinter.messagebox.showinfo("Info Box","Correct. You're offiacially a maths whiz.")
    elif int(guess) <= int(product):
        tkinter.messagebox.showinfo("Info Box","Incorrect. Try a product higher.")
    elif int(guess) >= int(product):
        tkinter.messagebox.showinfo("Info Box","Incorrect. Try a product lower.")

label_1 = Label(window,text="Welcome to our game! Press the green button to start.",fg="white",bg="black")
label_1.place(x=5,y=25)
entry_1 = Entry(window,width=15)
entry_1.place(x=90,y=52)
button_1 = Button(window,text="GREEN",bg="orange",command=strt_infobox)
button_1.place(x=10,y=50)
button_2 = Button(window,text="ORANGE",bg="green",command=guess_infobox)
button_2.place(x=215,y=50)

window.mainloop()