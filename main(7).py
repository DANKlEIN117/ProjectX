import tkinter as tk

def register_user():
    pass


def login_user():
    pass





root = tk()
root.title("Banking App")
root.geometry("400x300")
root.configure(bg="indigo")

frame = tk.Frame(root, bg="yellow", padx=20, pady=20, relief="ridge", bd=5)
frame.pack(pady=50)

tk.Label(frame, text="Banking App", font=("Arial", 16, "bold"), bg="magenta").pack(pady=10)

tk.Label(frame, text="Username:", bg="white",anchor="w").pack()
entry_username = tk.Entry(frame, width=30)
entry_username.pack(pady=5)

tk.Label(frame, text="Password:", bg="white").pack()
entry_password = tk.Entry(frame, width=30, show="*")
entry_password.pack(pady=5)

tk.Button(frame, text="Register", command=register_user, bg="#4CAF50", fg="white", width=15).pack(pady=5)
tk.Button(frame, text="Login", command=login_user, bg="#008CBA", fg="white", width=15).pack(pady=5)

root.mainloop()


