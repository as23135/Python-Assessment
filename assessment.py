#--------------------------------------------------------------------------------------------------------------------
# [Imports] - Section for all imports that are required for this system to run.
#--------------------------------------------------------------------------------------------------------------------
import tkinter as tk
import time
import os
import json
#--------------------------------------------------------------------------------------------------------------------
# [Tabled Data] - Store important data and flags/debounces to ensure the system does not break.
#--------------------------------------------------------------------------------------------------------------------
ITEMS = {
    "Inflatable Pool": 75,
    "Big Bouncy Castle": 200,
    "Small Bouncy Castle": 100,
    "Chairs": 15,
    "Paper Plates": 0.20,
    "Plastic Cups": 0.20,
    "Spoon & Forks": 0.15,
}

Logged_Customers = {}

RECEIPT_NUMBER = 0
TARGET_CUSTOMER = None
#--------------------------------------------------------------------------------------------------------------------
# [Functions & Utilities] - Functions and Utitilities to make things easier.
#--------------------------------------------------------------------------------------------------------------------
def show_error(message = "NO MESSAGE ATTACHED"):
    error = tk.Toplevel(root)
    error.title("Error")
    error.geometry("300x30")
    error.resizable(False, False)
    
    warning_label = tk.Label(error, text=message, fg="#ff3333")
    warning_label.pack(fill="both")

def log_receipt(customerName = None): # we do CustomerName = None so that if there is nothing sent the parameter will be set to None, then the code won't break because we just detect for None and return it.
    if customerName == None:
        return
    global Receipt_Number
    
    Receipt_Number += 1

def check_customer():
    global TARGET_CUSTOMER
    customer = customerName_textbox.get() or None
    print(customer)
    if customer == None:
        return
    
    if customer not in Logged_Customers:
        print("NOT FOUND")
        
        TARGET_CUSTOMER = None
        target_customer_label.config(text=f"SELECTED CUSTOMER: {TARGET_CUSTOMER}" or "NO CUSTOMER SELECTED", bg="#B63939")
    else:
        print("FOUND")
        print(Logged_Customers[customer])
        #add_customer_labels()
        TARGET_CUSTOMER = customer
        target_customer_label.config(text=f"SELECTED CUSTOMER: {TARGET_CUSTOMER}" or "NO CUSTOMER SELECTED", bg="#41AA2A")

#---> Iterates through all existing rentals and makes a label for them.
def setup_labels():
    for got_label in customer_list.winfo_children():
        got_label.destroy()
    
    customer_name_label = tk.Label(customer_list, text="Existing Rentals", width=35, height=2, padx=3, bg="#DBDBDB")
    customer_name_label.pack(fill="x", padx=5, pady=5)
    
    for customers in Logged_Customers:
        label = tk.Label(customer_list, text=("Name: " + customers, "Item: " + Logged_Customers[customers][0], "Quantity: " + Logged_Customers[customers][1], f"Total: {(ITEMS[Logged_Customers[customers][0]] * int(Logged_Customers[customers][1]))}"), width=50, height=1)
        label.pack(pady=1, padx=5, fill="x")
        
    print(Logged_Customers)
    
    with open("logged_customers.txt", "w") as file:
        json.dump(Logged_Customers, file)

def remove_customer():
    customer = customerName_textbox.get() or None
    print(customer)
    if customer == None:
        show_error("NO CUSTOMER INPUT")
        return
    
    if not customer in Logged_Customers:
        show_error("CUSTOMER DOES NOT HAVE AN ACTIVE RENTAL")
        return
    
    del(Logged_Customers[customer])
    setup_labels()

def add_customer():
    customer = customerName_textbox.get() or None
    print(customer)
    if customer == None:
        show_error("NO CUSTOMER INPUT")
        return
    
    quantity = quantity_textbox.get() or None
    print(quantity)
    if quantity == None:
        show_error("NO QUANTITY INPUT")
        return
    
    item = opt.get() or None
    print("easy", item)
    if item == None:
        show_error("NO ITEM INPUT")
        return
    
    Logged_Customers[customer] = [item, quantity]
    log_receipt(customer)
    setup_labels()
#--------------------------------------------------------------------------------------------------------------------
# [Gui Setup] - Section for setting up the base of the gui.
#--------------------------------------------------------------------------------------------------------------------
root = tk.Tk()
root.title("Party Rentals Inc.")
root.geometry("1000x1000")
root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

sidebar = tk.Frame(root, bg="#ffffff", width=50, relief="sunken")
sidebar.pack(side="left", fill="both", expand=True)

search_label = tk.Label(sidebar, width=35, height=2, text="Enter Customer Name")
search_label.pack(fill="x", padx=5, pady=5)
customerName_textbox = tk.Entry(sidebar, width=35, bg="#f7f7f7")
customerName_textbox.pack(fill="x", padx=5)
target_customer_label = tk.Label(sidebar, text=f"SELECTED CUSTOMER: {TARGET_CUSTOMER}" or "NO CUSTOMER SELECTED", width=30, height=1, bg="#B63939")
target_customer_label.pack(fill="x", padx=5, pady=5)

search_enter_button = tk.Button(sidebar, text="Search For Customer", width=35, height= 2, command=check_customer)
search_enter_button.pack(fill="x", padx=5, pady=5)

#---> Dropdown menu for assigning items for customers that will rent stuff.
dropdown_buttons = [f"Inflatable Pool",
                    f"Big Bouncy Castle",
                    f"Small Bouncy Castle",
                    f"Chairs",
                    f"Paper Plates",
                    f"Plastic Cups",
                    f"Spoon & Forks",
                    ]

opt = tk.StringVar(value="Select an item.")
dropdown = tk.OptionMenu(sidebar, opt, *dropdown_buttons)
dropdown.pack(fill="x", padx=5, pady=5)
dropdown.config(width=20)

quantity_label = tk.Label(sidebar, width=35, height=2, text="Enter Quantity Amount")
quantity_label.pack(fill="x", padx=5, pady=5)
quantity_textbox = tk.Entry(sidebar, width=35, bg="#f7f7f7")
quantity_textbox.pack(fill="x", padx=5)

#---> Buttons for applying and removing rentals.
add_rental_button = tk.Button(sidebar, text="Add Rental", width=35, height=1, bg="#49C320",command=add_customer)
add_rental_button.pack(fill="x", padx=5, pady=5)
remove_rental_button = tk.Button(sidebar, text="Remove Rental", width=35, height=1, bg="#C32020",command=remove_customer)
remove_rental_button.pack(fill="x", padx=5, pady=5)

customer_list = tk.Listbox(root)
customer_list.pack(side="right", fill="both", expand=True, padx=10,)


if not os.path.exists("logged_customers.txt"):
    Logged_Customers = {}
    with open("logged_customers.txt", "w", encoding="utf-8") as file:
        json.dump(Logged_Customers, file)
else:
    with open("logged_customers.txt", "r", encoding="utf-8") as file:
        try:
            Logged_Customers = json.load(file)
        except json.JSONDecodeError:
            Logged_Customers = {}

setup_labels()
    #customer_list.insert(tk.Label, customers)
#if customerName_textbox ==
root.mainloop()