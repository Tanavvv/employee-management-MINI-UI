import tkinter as tk

root = tk.Tk()
root.title("my application")
root.geometry("800x500")


hello_label=tk.Label(root,text="hello world", font=('Arial',20))
hello_label.pack(pady=50)


def say_hello():
    print("button clicked")
hello_button=tk.Button(root,text="click me", command="say_hello")
hello_button.pack()
root.mainloop()
