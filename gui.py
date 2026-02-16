import tkinter as tk
from tkinter import messagebox

import savefile_manager
import expense_manager



# Main Window
main_window = tk.Tk()

main_window.title("Expense Tracker")
main_window.geometry("700x400")
main_window.resizable(False, False)

main_window.columnconfigure(0, weight = 1)
main_window.columnconfigure(1, weight = 2)
main_window.rowconfigure(0, weight = 1)

    #left frame
left_frame = tk.Frame(main_window, padx = 20, pady = 20)
left_frame.grid(row = 0, column = 0, sticky = "nsew")
    #right frame
right_frame = tk.Frame(main_window, padx = 20, pady = 20)
right_frame.grid(row = 0, column = 1, sticky = "nsew")



#Left Frame Child Elements#

# File Name Label
tk.Label(left_frame, text = "List Name").pack(pady = (20, 0))
file_name_entry = tk.Entry(left_frame)
file_name_entry.pack()

# Amount Label
tk.Label(left_frame, text="Amount").pack(pady = (15, 0))
amount_entry = tk.Entry(left_frame)
amount_entry.pack()

# Category Label
categories = ["Food", "Transport", "Bills", "Fun"]

selected_category = tk.StringVar()
selected_category.set(categories[0])

tk.Label(left_frame, text = "Category").pack(pady= (15,0))

for category in categories:
    tk.Radiobutton(

        left_frame,
        text = category,
        variable = selected_category,
        value = category 

    ).pack()

# Add Expense Button
def handle_add_expense():
    filename = file_name_entry.get() + ".json"
    amount = amount_entry.get()
    category = selected_category.get()

    if not amount:
        messagebox.showerror("Error", "Amount required")
        return

    try:
        expense_manager.add_expense(savefile_manager.initialize_file(filename), amount, category)
        #messagebox.showinfo("Success", "Expense added")

        amount_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Invalid amount")

def add_and_refresh():
    handle_add_expense()
    refresh_display()

tk.Button(left_frame, text = "Add Expense", command = add_and_refresh).pack(pady = 10, anchor = "s")



# Right Frame Child Elements #

# Expenses Display
def refresh_display():
    expenses_display.delete(0, tk.END)

    filename = savefile_manager.initialize_file(file_name_entry.get() + ".json")
    expenses = savefile_manager.load_file(filename)

    for expense in expenses:
        line = f"{expense['category']} - {expense['amount']:.2f}"
        expenses_display.insert(tk.END, line)

    total = expense_manager.get_total(filename)
    total_label.config(text = f"Total: {total:.2f}€")


tk.Label(right_frame, text = "Expenses", font = ("Arial", 14)).pack()

expenses_display = tk.Listbox(right_frame, width = 40, height = 15)
expenses_display.pack(pady = 10)

# Total Label
total_label = tk.Label(right_frame, text = "Total: 0.00€", font = ("Arial", 12, "bold"))
total_label.pack(pady = 10)



main_window.mainloop()