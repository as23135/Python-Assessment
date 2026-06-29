#--------------------------------------------------------------------------------------------------------------------
# [Imports] - Section for all imports that are required for this system to run.
#--------------------------------------------------------------------------------------------------------------------
import tkinter as tk
import time
#--------------------------------------------------------------------------------------------------------------------
# [Tabled Data] - Store important data and flags/debounces to ensure the system does not break.
#--------------------------------------------------------------------------------------------------------------------
debounces = {
    
}

COOLDOWNS = {
    
}

ITEMS = {
    "Inflatable Pool": 75,
    "Big Bouncy Castle": 200,
    "Small Bouncy Castle": 100,
    "Chairs": 15,
    "Paper Plates": 0.20 * 20,
    "Plastic Cups": 0.20 * 20,
    "Spoon & Forks": 0.15 * 20, 
}

Receipt_Number = 0

Logged_Customers = {}
#--------------------------------------------------------------------------------------------------------------------
# [Functions & Utilities] - Functions and Utitilities to make things easier.
#--------------------------------------------------------------------------------------------------------------------
def log_receipt(CustomerName = None):
    if CustomerName == None:
        return
    global Receipt_Number
    
    Logged_Custom = CustomerName
    
    Receipt_Number += 1
    

#--------------------------------------------------------------------------------------------------------------------
# [Gui Setup] - Section for setting up the base of the gui.
#--------------------------------------------------------------------------------------------------------------------
root = tk.Tk()
root.title("Party Rentals Inc.")

purchase_button = tk.Button(root, text="Finalize", width=25, height=2, command=log_receipt)
purchase_button.pack()

customerName_textbox = tk.Entry(root, width=35)
customerName_textbox.pack(pady=10)
customerName_textbox.insert("1", "Enter customer name here.")

if customerName_textbox ==
root.mainloop()