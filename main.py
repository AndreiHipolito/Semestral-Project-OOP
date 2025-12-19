# main.py
import tkinter as tk
from database import Database
from gui import SalesSystemGUI

# ============ MAIN APPLICATION ============
if __name__ == "__main__":
    root = tk.Tk()
    db = Database()
    app = SalesSystemGUI(root, db)
    root.mainloop()