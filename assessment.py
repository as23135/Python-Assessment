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

Logged_Customers = {
    "test": False
}
#--------------------------------------------------------------------------------------------------------------------
# [Functions & Utilities] - Functions and Utitilities to make things easier.
#--------------------------------------------------------------------------------------------------------------------
def log_receipt(customerName = None): # we do CustomerName = None so that if there is nothing sent the parameter will be set to None, then the code won't break because we just detect for None and return it.
    if customerName == None:
        return
    global Receipt_Number
    
    Logged_Custom = customerName
    
    Receipt_Number += 1
    
def check_customer():
    customer = customerName_textbox.get() or None
    print(customer)
    if customer == None:
        return
    
    if customer not in Logged_Customers:
        print("NOT FOUND")
    else:
        print("FOUND")
        print(Logged_Customers[customer])
        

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
enter_button = tk.Button(root, text="Enter", width=15, height= 2, command=check_customer)
enter_button.pack(pady=10)
#if customerName_textbox ==
root.mainloop()