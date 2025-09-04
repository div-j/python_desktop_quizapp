from tkinter import *
#window
window = Tk()
#app title
window.title("Temperature Converter")
#app screen size
window.geometry("400x600")

#title label
title = Label(window,text="Temperature Converter", font=("Arial", 24, "bold"))
title.pack(pady=20)

def convert_temp():
    try:
        temp = float( input_entry.get())
        choice = conversion_options.get()

        if choice == "Celsius to Fahrenheit":
            result = (temp*9/5)+32
            result_label.config(text=f"{temp:.1f} ℃ = {result:.1f} ℉")
        elif choice == "Fahrenheit to Celsius":
            result = (temp-32)*5/9
            result_label.config(text=f"{temp:.1f} ℉ = {result:.1f} ℃ ")
        elif choice == "Celsius to Kelvin":
            result = temp + 273.15
            result_label.config(text=f"{temp:.1f} ℃ = {result:.1f} K")
        
        elif choice == "Kelvin to Celsius":
            result = temp - 273.15
            result_label.config(text=f"{temp:.1f} K = {result:.1f} ℃")

        elif choice == "Fahrenheit to Kelvin":
            result = (temp - 32) * 5/9 + 273.15
            result_label.config(text=f"{temp:.1f} ℉ = {result:.1f} K")
            
        elif choice == "Kelvin to Fahrenheit":
            result = (temp - 273.15) * 9/5 + 32
            result_label.config(text=f"{temp:.1f} K = {result:.1f} ℉")
        else:
            result_label.config(text="Select a conversion type.")
    except ValueError:
        result_label.config(text="Invalid input. Please enter a number.")

#input label
input_label = Label(window, text="Enter Temperature:", font=("Arial", 14))
input_label.pack(pady=10)
#input entry
input_entry = Entry(window, font=("Arial", 14))
input_entry.pack(pady=10)

#convertion list
import tkinter.ttk as ttk
conversion_options = ttk.Combobox(window, values=["Celsius to Fahrenheit", 
                                                  "Fahrenheit to Celsius", 
                                                  "Celsius to Kelvin", 
                                                  "Kelvin to Celsius", 
                                                  "Fahrenheit to Kelvin", 
                                                  "Kelvin to Fahrenheit"], font=("Arial", 13))
conversion_options.set("Select conversion")
conversion_options.pack(pady=10)

#convert button
convert = Button(window, text="Convert", font=("Arial", 14), bg="blue", fg="white", command=convert_temp)
convert.pack(pady=20)

#result label
result_label = Label(window, text="", font=("Arial", 16))
result_label.pack(pady=20)

window.mainloop()