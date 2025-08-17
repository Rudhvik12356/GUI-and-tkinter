from tkinter import *

screen = Tk()

screen.config(bg = "cyan")
screen.title("Template")
screen.geometry("500x500")

Label(screen, text = "Templates", fg = "red", bg = "cyan", font="Arial 20 bold underline").place(x = 175, y = 20)
Label(screen, text = "Pick a template: ", fg = "red", bg = "cyan", font = "Arial 10 bold").place(x = 150, y = 100)
Label(screen, text = "Name your project:", fg = "red", bg = "cyan", font="Arial 10 bold").place(x = 150, y = 150)

template = Entry(screen, width=30, justify = "center")
template.place(x =277, y = 100)

project = Entry(screen, width = 30, justify="center")
project.place(x = 277, y = 150)

button = Button(screen, text = "Create Repl")
button.place(relx = 0.5, rely = 0.5, anchor = "center")
screen.mainloop()