from tkinter import*
from tkinter import messagebox

def click():
    answer = (messagebox.askyesnocancel(message="Do you want to retry a thing", title="askyesnocancel"))
    if answer==True:
        print("You have tried a thing")
    if answer==False:
        print("You have not retried a thing")
    if answer == None:
        print("Youve cancelled a thing")



window = Tk()
button = Button(window,command=click,text="Click me")
button.pack()






window.mainloop()