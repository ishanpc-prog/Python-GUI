from tkinter import *

window = Tk()
window.geometry("300x300")
window.title("Mathematical table genarator")
window.config(background="black")

label_1 = Label(window,text="Mathematical table",bg="black",fg="white")
label_1.place(x=130,y=15)
label_2 = Label(window,text="Number and range:",bg="black",fg="white")
label_2.place(x=5,y=50)
label_3 = Label(window,text="",bg="black",fg="white")
label_3.place(x=80,y=100)
button_1 = Label(window,text="Generate",bg="green")
button_1.place(x=80,y=85)

window.mainloop()