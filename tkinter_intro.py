from tkinter import *
window = Tk()

window.title("Temperature Converter")
window.geometry("350x600")

mylabel = Label(window,text="Hello Tkinter")
mylabel.pack()

user_data = Entry(window, )
user_data.pack()

button = Button(window, text="Submit")
button.pack()



window.mainloop()


