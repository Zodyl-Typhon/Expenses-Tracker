import tkinter as tk
from tkinter import messagebox
from backend.storage import load_expenses, save_expenses, create_expense

# -------------------- Data --------------------
expenses = load_expenses()

# -------------------- Functions --------------------

def refresh_listbox():  # ORIGINAL
    """Shows all expenses in the listbox"""
    listbox.delete(0, tk.END)
    for exp in expenses:
        text = f"{exp['category']} - {exp['amount']:.2f} RON ({exp['description']})"
        listbox.insert(tk.END, text)

def add_expense():  # ORIGINAL
    """Add a new expense"""
    try:
        exp = create_expense(
            amount_entry.get(),
            category_entry.get(),
            description_entry.get()
        )
    except ValueError as e:
        messagebox.showerror("Error", str(e))
        return

    expenses.append(exp)
    save_expenses(expenses)
    refresh_listbox()
    refresh_filtered_listbox()  # NEW: update filtered list as well

    # Clear entries
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)

def delete_expense():  # ORIGINAL
    """Delete selected expense"""
    selection = listbox.curselection()
    if not selection:
        messagebox.showwarning("Warning", "Select an expense first")
        return

    index = selection[0]
    expenses.pop(index)
    save_expenses(expenses)
    refresh_listbox()
    refresh_filtered_listbox()  # NEW: update filtered list as well

# -------------------- NEW FUNCTIONS FOR MONTH/YEAR FILTER --------------------

def filter_expenses(month, year):
    """Return expenses for the selected month and year"""
    filtered = []
    for exp in expenses:
        exp_month, exp_year = exp['date'][5:7], exp['date'][:4]  # "YYYY-MM-DD"
        if exp_month == month and exp_year == year:
            filtered.append(exp)
    return filtered

def refresh_filtered_listbox():
    """Refresh the listbox and monthly total based on selected month/year"""
    filtered = filter_expenses(month_var.get(), year_var.get())
    listbox.delete(0, tk.END)
    total = 0
    for exp in filtered:
        text = f"{exp['category']} - {exp['amount']:.2f} RON ({exp['description']})"
        listbox.insert(tk.END, text)
        total += exp['amount']

    total_label.config(text=f"Total: {total:.2f} RON")

# -------------------- GUI --------------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")

# Input fields
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Description").pack()
description_entry = tk.Entry(root)
description_entry.pack()

# Buttons
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Delete Selected", command=delete_expense).pack(pady=5)

# -------------------- NEW: Month & Year Filters --------------------
tk.Label(root, text="Filter by Month/Year").pack(pady=5)

month_var = tk.StringVar()
month_var.set("01")  # default
month_menu = tk.OptionMenu(root, month_var, *["01","02","03","04","05","06","07","08","09","10","11","12"])
month_menu.pack()

year_var = tk.StringVar()
year_var.set("2025")  # default
year_menu = tk.OptionMenu(root, year_var, *["2025","2026","2027"])
year_menu.pack()

# Update filtered list when month/year changes
month_var.trace("w", lambda *args: refresh_filtered_listbox())
year_var.trace("w", lambda *args: refresh_filtered_listbox())

# Listbox
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10, fill=tk.BOTH, expand=True)

# -------------------- NEW: Total Label --------------------
total_label = tk.Label(root, text="Total: 0.00€")
total_label.pack(pady=5)

# Initial load
refresh_listbox()
refresh_filtered_listbox()

root.mainloop()