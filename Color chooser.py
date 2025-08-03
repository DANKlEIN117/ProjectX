from tkinter import *
from tkinter import colorchooser
def click():
   
   
    window.config(bg=colorchooser.askcolor()[1])
window = Tk()
#text = Text(window)
#text.pack()
window.geometry('500x500')
button = Button(text="click me", command=click, bg="magenta")
button.pack()


window.mainloop()