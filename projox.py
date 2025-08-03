from tkinter import *


def order():
    pass

window = Tk()
   

#PhotoImage = PhotoImage("send.png")





listbox = Listbox(window)


listbox.config(background="pink", font=("Berlin san fb",12))
listbox.insert(0,"-----Order list-----")
listbox.insert(1,"Chips")
listbox.insert(2,"Bugger")
listbox.insert(3,"Chicken")
listbox.insert(4,"Beef")
listbox.insert(5,"Energy drink")
listbox.insert(6,"Soda")
listbox.insert(7,"Chapati")
listbox.insert(8,"Pizza")

button = Button(window, text="Order",
                command=order,
                activebackground="Blue",
                activeforeground="Red",
                cursor="hand2",
                compound="left",
                height=2,
                background="pink",
                font=("cooper black", 9),
                padx=5,
                pady=2,
                anchor="center",
                justify="left"
                

                
)
button.pack()

listbox.pack()



window.mainloop()