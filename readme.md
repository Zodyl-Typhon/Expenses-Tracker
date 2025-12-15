Expense Tracker (Python + Tkinter)

a) A desktop Expense Tracker app built with Python and Tkinter, which tracks
your expenses by amount, category and date. You can also filter by month and 
year and keep track of the total spent each month.

b) Features

- Add expenses with:
    amount
    category
    description
    date (auto-generated)
- Delete selected expenses
- Filter expenses by month and year
- Automatically calculate monthly total
- Persistent storage using JSON
- Simple and clean GUI
- Usable as an exe file

c) Project Structure

Expenses Tracker/
├── backend/
│   ├── __init__.py
│   └── storage.py        # Load, save, and create expenses
├── frontend/
│   ├── __init__.py
│   └── gui.py            # Tkinter GUI
├── data/
│   └── expenses.json     # Auto-created on first run
└── README.md

d) Built as an Executable (.exe)

The app can be packaged on Windows using PyInstaller:

1. Install PyInstaller:
    pip install pyinstaller


2. Build the executable:
    pyinstaller --onefile --windowed frontend.py


3. The compiled app will appear in:
    dist/frontend.exe

e) Tutorial 

1. Enter:
    Amount
    Category
    Description

2. Click Add Expense

3. Select a month and year to filter expenses
4. View the monthly total
5. Select an expense and click Delete Selected to remove it

f) Possible Improvements
- Categories dropdown
- Expense charts (monthly breakdown)
- Edit existing expenses
- Import/export data