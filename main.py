

from tkinter import*




window = Tk()

window.config(bg="#333333")
window.geometry("1000x1000")
menubar = Menu(window)
window.config(menu=menubar)
filemenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Files", menu=filemenu)
filemenu.add_command(label="open")
filemenu.add_command(label="save")
filemenu.add_separator()
filemenu.add_command(label="Exit",command=quit)

clipmenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label="Clip board", menu=clipmenu)
clipmenu.add_command(label="Pin to quick access")
clipmenu.add_command(label="copy")
clipmenu.add_command(label="paste")
clipmenu.add_command(label="Cut")
clipmenu.add_command(label="Copy path")
clipmenu.add_command(label="Paste short cut")

organmenu =Menu(menubar, tearoff=0)
menubar.add_cascade(label="Organise", menu=organmenu)
organmenu.add_command(label="Move to")
organmenu.add_command(label="copy to")
organmenu.add_command(label="Delete")
organmenu.add_command(label="Rename")

newmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="New", menu=newmenu)
newmenu.add_command(label="New folder")
newmenu.add_command(label="New item")
newmenu.add_command(label="Easy access")

opmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Open",menu=opmenu)
opmenu.add_command(label="Properties")
opmenu.add_command(label="Open")
opmenu.add_command(label="Edit")
opmenu.add_command(label="History")

smenu = Menu(menubar,tearoff=0)
menubar.add_cascade(label="Select",menu=smenu)
smenu.add_command(label="Select all")
smenu.add_command(label="select none")
smenu.add_command(label="Invert selection")

smenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Send",menu=smenu)
smenu.add_command(label="Share")
smenu.add_command(label="Email")
smenu.add_command(label="Zip")
smenu.add_command(label="Burn to disc")
smenu.add_command(label="Print")
smenu.add_command(label="Fax")

window.title("File Explorer")

accmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Access", menu=accmenu)
accmenu.add_command(label="Remove access")
accmenu.add_command(label="Advanced security")

panmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Panes", menu=panmenu)
panmenu.add_command(label="Navigation pane")
panmenu.add_command(label="Previous pane")
panmenu.add_command(label="Details pane")

vmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="View", menu = vmenu)
vmenu.add_command(label="Extra large icons")
vmenu.add_command(label="Small icons")
vmenu.add_command(label="Tiles")
vmenu.add_command(label="Large icons")
vmenu.add_command(label="Lists")
vmenu.add_command(label="Content")
vmenu.add_command(label="Medium")
vmenu.add_command(label="Details")

cmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Current view", menu = cmenu)
cmenu.add_command(label="Sort by")
cmenu.add_command(label="Add columns")
cmenu.add_command(label="Size all columns to fit")
cmenu.add_command(label="Group by")

shmenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Show/Hide", menu = shmenu)
shmenu.add_command(label="Item check box")
shmenu.add_command(label="File name extention")
shmenu.add_command(label="Hiden items")
shmenu.add_command(label="Hide selected items")
shmenu.add_command(label="options")


window.mainloop()