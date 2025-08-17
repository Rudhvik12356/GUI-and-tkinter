from tkinter import *

screen = Tk()

screen.title("Buttons")
screen.geometry("500x500")
screen.config(background = "lime")

button1 = Button(screen, text = "Button1")
button1.place(relx = 0.5, rely = 0.2, anchor="center")

button2 = Button(screen, text = "Button2")
button2.place(relx = 0.2, rely = 0.35)

button3 = Button(screen, text = "Button3")
button3.place(relx = 0.7, rely = 0.35)

button4 = Button(screen, text="Button4")
button4.place(relx = 0.5, rely = 0.6, anchor="center")
screen.mainloop()