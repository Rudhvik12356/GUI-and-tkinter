from tkinter import *
from tkinter import messagebox

screen = Tk()

screen.title("Login")
screen.geometry("500x500")
screen.config(background = "lime")

def login():
    u = user.get()
    p = password.get()
    
    if u == "Rudhvik" and p == "Rudhvik123":
        Label(screen, text = "You have logged in", fg = "red", bg = "lime").pack()
        messagebox.showinfo("Login Message", "You have logged in succesfully")
    else:
        Label(screen, text = "Username and/or password is incorrect", fg = "red", bg = "lime").pack()
        messagebox.showwarning("Error Message", "Enter Valid Credintials Again")    
        
Label(screen, text = "Login", fg="red", bg = "lime", font="Arial 20 bold underline").place(x=200, y=20)
Label(screen, text = "Username: ", fg="red", bg = "lime", font="Arial 12 bold").place(x=100, y=100)
Label(screen, text = "Password: ", fg="red", bg = "lime", font="Arial 12 bold").place(x=100, y=150)

user = Entry(screen, width=30, justify="center")
user.place(x = 200, y=100)

password = Entry(screen, width=30, justify="center")
password.place(x = 200, y=150)

button = Button(screen, text="Submit", command=login)
button.place(relx = 0.5, rely = 0.5, anchor="center" )
screen.mainloop()