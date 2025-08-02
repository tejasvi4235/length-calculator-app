from tkinter import *
from tkinter import messagebox

def convert_inches_to_cm():
    """Converts the input inches to centimeters and displays the result."""
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        label_result.config(text=f"{centimeters:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for inches.")

# Create the main application window
root = Tk()
root.title("Inches to Centimeters Converter")
root.geometry("300x150") # Set window size

# Create a label for input
label_inches = Label(root, text="Enter Length in Inches:")
label_inches.pack(pady=10)

# Create an entry widget for user input
entry_inches = Entry(root)
entry_inches.pack(pady=5)

# Create a button to trigger the conversion
convert_button = Button(root, text="Convert", command=convert_inches_to_cm)
convert_button.pack(pady=10)

# Create a label to display the result
label_result = Label(root, text="Result: ")
label_result.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()
