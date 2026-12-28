import tkinter

def convert_to_km():
    km_value = 0
    km_value = float(mile_input.get()) * 1.60934
    km_value_label.config(text=km_value)

window = tkinter.Tk()
window.title("Mile to KM Converter")
window.minsize(width=50, height=30)

window.config(padx=10, pady=10)
# Input
mile_input = tkinter.Entry()
mile_input.grid(row=0, column=1)

# Miles Label
mile_label = tkinter.Label(text="Miles")
mile_label.grid(row=0, column=2)

# Is Equal To Label
is_equal_label = tkinter.Label(text="is equal to")
is_equal_label.grid(row=1, column=0)

# Km Value Label
km_value_label = tkinter.Label(text="0")
km_value_label.grid(row=1, column=1)

# Km Label
km_label = tkinter.Label(text="Km")
km_label.grid(row=1, column=2)

# Button
calculate_button = tkinter.Button(text="Calculate", command=convert_to_km)
calculate_button.grid(row=2, column=1)



window.mainloop()