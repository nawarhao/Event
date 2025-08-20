from tkinter import *

#window
window = Tk()
window.title("Event handler")
window.geometry("100x100")

#event hander for key press
def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)
    
window.bind("<Key>", handle_keypress)

def handle_click(event):
    print("\nThe button was clicked!!")
    
button = Button(text="click me!")
button.pack()
    
button.bind("<Button-1>", handle_click)
    
window.mainloop()