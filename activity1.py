from tkinter import *
window=Tk()
window.geometry("500x500")
window.title("Event handling")
def handle_button_click(event):
    """A message pops up when a button on the tkinter window is pressed"""
    print("A button has been pressed")
window.bind("<Button-1>", handle_button_click)
def handle_key_press(event):
    """A message pops up when a key is pressed"""
    print("A key has been pressed")
window.bind("<Key>", handle_key_press)
btn=Button(window, text="Click meee")
btn.pack()
window.mainloop()