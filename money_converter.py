from tkinter import *

window = Tk()
window.geometry("250x175")
window.title("USD to INR Converter")
window.config(background="black")

def convert():
    dollar = int(entry_1.get())
    rupee = (dollar*83)
    label_2.config(text="Result in INR: " + str(rupee) + " INR")

label_1 = Label(window,text="Enter in USD ($) :",fg="white",bg="black")
label_1.place(x=25,y=25)
entry_1 = Entry(window,width=15)
entry_1.place(x=125,y=25)
label_2 = Label(window,text="Result in INR:",fg="white",bg="black")
label_2.place(x=25,y=125)
button_1 = Button(window,text="Convert",background="green",width=15,command=convert)
button_1.place(x=75,y=75)

window.mainloop()