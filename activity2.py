from tkinter import *
from tkinter import messagebox
window=Tk()
window.geometry("500x500")
window.title("Event handling")
def handle_button_click(event):
    messagebox.showwarning("virus found", "Alert! Virus has been found on your device!")
btn=Button(window, text="Scan for virus")
window.bind("<Button-1>", handle_button_click)
btn.pack()
window.mainloop()