import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

class SalesSystemGUI:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.cart = []
        self.setup_gui()
        
    
    def setup_gui(self):
        self.root.title("Hardware & Construction Sales System")
        self.root.geometry("1920x1080")
        self.create_gui()
    
    def create_gui(self):
        # Header
        header = tk.Frame(self.root, bg='#2c3e50', height=80)
        header.pack(fill='x', padx=10, pady=10)
        header.pack_propagate(False)
        tk.Label(header, text="HARDWARE & CONSTRUCTION SALES SYSTEM", 
                font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50').pack(expand=True)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Sidebar
        sidebar = tk.Frame(main_frame, width=220, bg='#34495e')
        sidebar.pack(side='left', fill='y', padx=(0, 10))
        sidebar.pack_propagate(False)
        
        # Products section
        tk.Label(sidebar, text="PRODUCTS", font=('Arial', 12, 'bold'), 
                fg='white', bg='#34495e').pack(pady=(10, 10))
        
        tk.Button(sidebar, text="Go Shop", font=('Arial', 11, 'bold'), 
                 bg='#9b59b6', fg='white', width=18, height=2,
                 command=self.show_all_products).pack(pady=8)
        
        # Admin section
        tk.Label(sidebar, text="ADMIN", font=('Arial', 12, 'bold'), 
                fg='white', bg='#34495e').pack(pady=(20, 10))
        
        tk.Button(sidebar, text="ADMIN PANEL", font=('Arial', 11, 'bold'), 
                 bg='#e74c3c', fg='white', width=18, height=2,
                 command=self.show_admin_panel).pack(pady=8)
        tk.Button(sidebar, text="SALES HISTORY", font=('Arial', 11, 'bold'), 
                 bg='#16a085', fg='white', width=18, height=2,
                 command=self.show_sales_history).pack(pady=8)
        
        # Cart summary
        cart_frame = tk.Frame(sidebar, bg='#2c3e50', relief='raised', bd=2, height=150)
        cart_frame.pack(fill='x', pady=(20, 10), padx=5)
        cart_frame.pack_propagate(False)
        
        tk.Label(cart_frame, text="🛒 SHOPPING CART", font=('Arial', 14, 'bold'), 
                fg='white', bg='#2c3e50').pack(pady=(12, 10))
        
        self.cart_items_label = tk.Label(cart_frame, text="Items: 0", font=('Arial', 12, 'bold'), 
                                        fg='#3498db', bg='#2c3e50')
        self.cart_items_label.pack(pady=3)
        
        self.cart_total_label = tk.Label(cart_frame, text="Total: ₱0.00", font=('Arial', 13, 'bold'),  
        fg='#2ecc71', bg='#2c3e50')
        self.cart_total_label.pack(pady=3)
        
        button_container = tk.Frame(cart_frame, bg='#2c3e50')
        button_container.pack(fill='x', padx=10, pady=(8, 11))
        
        tk.Button(button_container, text="VIEW CART & CHECKOUT", font=('Arial', 9, 'bold'), 
                 bg='#f39c12', fg='white', height=3,
                 command=self.view_cart).pack(fill='x', expand=True)
        
        # Content area
        content_frame = tk.Frame(main_frame, bg='#ecf0f1')
        content_frame.pack(side='left', fill='both', expand=True)
        
        # Search and Filter
        search_frame = tk.Frame(content_frame, bg='#ecf0f1')
        search_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(search_frame, text="Search:", font=('Arial', 10), bg='#ecf0f1').pack(side='left')
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=40, 
                font=('Arial', 10))
        search_entry.pack(side='left', padx=5)
        self.search_var.trace_add('write', self.search_products)
        
        tk.Label(search_frame, text="Go to:", font=('Arial', 10), bg='#ecf0f1').pack(side='left', padx=(20, 5))
        self.dept_var = tk.StringVar()
        self.dept_combo = ttk.Combobox(search_frame, textvariable=self.dept_var, 
                                       state='readonly', width=15, font=('Arial', 10))
        self.dept_combo['values'] = ['All', 'Hardware', 'Construction']
        self.dept_var.set('All')
        self.dept_combo.pack(side='left', padx=5)
        self.dept_combo.bind('<<ComboboxSelected>>', self.filter_by_department)
        
        tk.Label(search_frame, text="Category:", font=('Arial', 10), bg='#ecf0f1').pack(side='left', padx=(20, 5))
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(search_frame, textvariable=self.category_var, 
                                          state='readonly', width=20, font=('Arial', 10))
        self.category_combo.pack(side='left', padx=5)
        self.category_combo.bind('<<ComboboxSelected>>', self.filter_by_category)
        
        self.products_frame = tk.Frame(content_frame, bg='#ecf0f1')
        self.products_frame.pack(fill='both', expand=True)
        self.show_welcome()

    def update_category_filter(self, department):
        categories = ["All"] + self.db.get_categories_by_department(department)
        self.category_combo['values'] = categories
        self.category_var.set('All')

    def show_welcome(self):
        self.clear_products_frame()
        welcome_frame = tk.Frame(self.products_frame, bg='#ecf0f1')
        welcome_frame.pack(fill='both', expand=True)
        
        tk.Label(welcome_frame, text="🎉 WELCOME TO", font=('Arial', 24, 'bold'), 
                bg='#ecf0f1', fg='#2c3e50').pack(pady=(100, 10))
        tk.Label(welcome_frame, text="HARDWARE & CONSTRUCTION SALES SYSTEM", 
                font=('Arial', 20, 'bold'), bg='#ecf0f1', fg='#3498db').pack(pady=(0, 30))
        tk.Label(welcome_frame, text="Click 'Go Shop' to start shopping!", 
                font=('Arial', 14), bg='#ecf0f1', fg='#7f8c8d').pack(pady=10)

    def show_all_products(self):
        self.current_department = "All"
        self.clear_products_frame()
        self.update_category_filter("All")
        products = self.db.get_products_by_department("All")
        self.display_products(products)
    
    def display_products(self, products):
        self.clear_products_frame()
        if not products:
            tk.Label(self.products_frame, text="No products found", 
                    font=('Arial', 14), bg='#ecf0f1').pack(expand=True)
            return
        
        canvas = tk.Canvas(self.products_frame, bg='#ecf0f1')
        scrollbar = ttk.Scrollbar(self.products_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#ecf0f1')
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Group products by department and category
        departments = {}
        for product in products:
            dept = product[1]
            if dept not in departments:
                departments[dept] = {}
            
            category = product[2]
            if category not in departments[dept]:
                departments[dept][category] = []
            departments[dept][category].append(product)
        
        row = 0
        for dept, categories in departments.items():
            # Department header
            dept_frame = tk.Frame(scrollable_frame, bg='#34495e', height=40)
            dept_frame.grid(row=row, column=0, columnspan=3, sticky='ew', padx=10, pady=(10, 5))
            dept_frame.grid_propagate(False)
            tk.Label(dept_frame, text=dept.upper(), font=('Arial', 13, 'bold'), 
                    fg='white', bg='#34495e').pack(expand=True)
            row += 1
            
            # Categories within department
            for category, category_products in categories.items():
                # Category header
                cat_frame = tk.Frame(scrollable_frame, bg='#7f8c8d', height=35)
                cat_frame.grid(row=row, column=0, columnspan=3, sticky='ew', padx=10, pady=(5, 5))
                cat_frame.grid_propagate(False)
                tk.Label(cat_frame, text=category, font=('Arial', 12, 'bold'), 
                        fg='white', bg='#7f8c8d').pack(expand=True)
                row += 1
                
                # Products in this category
                col = 0
                for product in category_products:
                    card = self.create_product_card(scrollable_frame, product)
                    card.grid(row=row, column=col, padx=8, pady=8, sticky='nsew')
                    col += 1
                    if col == 3:
                        col = 0
                        row += 1
                if col > 0:
                    row += 1
        
        for i in range(3): scrollable_frame.grid_columnconfigure(i, weight=1)
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def create_product_card(self, parent, product):
        card = tk.Frame(parent, bg='white', relief='solid', bd=1, width=400, height=200)
        card.pack_propagate(False)
        
        # Header with product name
        header = tk.Frame(card, bg='#3498db', height=35)
        header.pack(fill='x')
        header.pack_propagate(False)
        tk.Label(header, text=product[3], font=('Arial', 11, 'bold'), 
                bg='#3498db', fg='white', wraplength=230).pack(expand=True, padx=5)
        
        # Content area
        content = tk.Frame(card, bg='white')
        content.pack(fill='both', expand=True, padx=10, pady=8)
        
        # Department and Category info
        dept_frame = tk.Frame(content, bg='white')
        dept_frame.pack(anchor='w', fill='x', pady=(0, 3))
        tk.Label(dept_frame, text=f"Dept:", font=('Arial', 9, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left')
        tk.Label(dept_frame, text=f" {product[1]}", font=('Arial', 9), 
                bg='white', fg='#7f8c8d').pack(side='left')
        
        cat_frame = tk.Frame(content, bg='white')
        cat_frame.pack(anchor='w', fill='x', pady=(0, 5))
        tk.Label(cat_frame, text=f"Category:", font=('Arial', 9, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left')
        tk.Label(cat_frame, text=f" {product[2]}", font=('Arial', 9), 
                bg='white', fg='#7f8c8d').pack(side='left')
        
        # Description
        desc_text = product[4] if product[4] else "No description"
        tk.Label(content, text=desc_text, font=('Arial', 9), 
                bg='white', fg='#34495e', wraplength=230, justify='left').pack(anchor='w', pady=8)
        
        try:
            # Get actual variants from database
            variants = self.db.get_product_variants(product[0])
            variant_count = len(variants) if variants else 0
            
            if variant_count == 0:
                # NO VARIANTS - Show add variant prompt
                tk.Label(content, text="⚠️ No variants available", font=('Arial', 10, 'bold'), 
                        bg='white', fg='#e74c3c').pack(pady=15)
                
                # Add variant button (for admin)
                btn_frame = tk.Frame(card, bg='white', height=35)
                btn_frame.pack(side='bottom', fill='x', padx=5, pady=5)
                btn_frame.pack_propagate(False)
                
                tk.Button(btn_frame, text="➕ ADD VARIANT (ADMIN)", font=('Arial', 9, 'bold'), 
                         bg='#95a5a6', fg='white', height=2,
                         command=lambda p=product: self.show_admin_add_variant(p)).pack(fill='both', expand=True)
            
            elif variant_count == 1:
                # SINGLE VARIANT - Show direct purchase option
                variant = variants[0]
                
                # Price section
                price_frame = tk.Frame(content, bg='white')
                price_frame.pack(fill='x', pady=(5, 5))
                tk.Label(price_frame, text=f"₱{variant[3]:,.2f}", font=('Arial', 14, 'bold'), 
                        bg='white', fg='#e74c3c').pack(side='left')
                
                # Stock indicator
                stock_frame = tk.Frame(content, bg='white')
                stock_frame.pack(fill='x', pady=(0, 8))
                
                stock_text = f"Stock: {variant[4]}"
                stock_color = '#2ecc71' if variant[4] > 10 else '#f39c12' if variant[4] > 0 else '#e74c3c'
                stock_bg = '#e8f6f3' if variant[4] > 10 else '#fef9e7' if variant[4] > 0 else '#fdedec'
                
                stock_label = tk.Frame(stock_frame, bg=stock_bg, relief='solid', bd=1)
                stock_label.pack(side='left', padx=(0, 10))
                tk.Label(stock_label, text=stock_text, font=('Arial', 10, 'bold'), 
                        bg=stock_bg, fg=stock_color, padx=5, pady=2).pack()
                
                # Variant name (show which variant this is)
                variant_frame = tk.Frame(content, bg='white')
                variant_frame.pack(fill='x', pady=(0, 5))
                tk.Label(variant_frame, text=f"Variant: {variant[2]}", font=('Arial', 9), 
                        bg='white', fg='#7f8c8d').pack(anchor='w')
                
                # ADD TO CART BUTTON
                btn_frame = tk.Frame(card, bg='white', height=40)
                btn_frame.pack(side='bottom', fill='x', padx=5, pady=5)
                btn_frame.pack_propagate(False)
                
                tk.Button(btn_frame, text="🛒 ADD TO CART", font=('Arial', 11, 'bold'), 
                         bg='#2ecc71', fg='white', height=2,
                         command=lambda p=product, v=variant: self.ask_quantity(p, v)).pack(fill='both', expand=True)
            
            else:
                # MULTIPLE VARIANTS - Show view variants button
                tk.Label(content, text=f"📦 Available Variants: {variant_count}", font=('Arial', 9, 'bold'), 
                        bg='white', fg='#9b59b6').pack(pady=5)
                
                # VIEW VARIANTS button
                btn_frame = tk.Frame(card, bg='white', height=35)
                btn_frame.pack(side='bottom', fill='x', padx=5, pady=5)
                btn_frame.pack_propagate(False)
                
                tk.Button(btn_frame, text="👁️ VIEW VARIANTS", font=('Arial', 10, 'bold'), 
                         bg='#9b59b6', fg='white', height=2,
                         command=lambda p=product: self.show_variants(p)).pack(fill='both', expand=True)
                
        except Exception as e:
            # Error handling
            tk.Label(content, text=f"Error loading variants: {str(e)}", font=('Arial', 9), 
                    bg='white', fg='#e74c3c').pack(pady=10)
        
        return card
    
    def ask_quantity(self, product, variant):
        """Ask user for quantity before adding to cart"""
        # Refresh variant data from database to ensure we have latest stock
        variants = self.db.get_product_variants(product[0])
        current_variant = next((v for v in variants if v[0] == variant[0]), None)
        
        if not current_variant:
            self.show_auto_close_notification("Product variant not found!", "info")
            return
        
        if current_variant[4] <= 0:
            messagebox.showwarning("Out of Stock", f"Sorry, {product[3]} is out of stock!")
            return
        
        # Create quantity selection window
        quantity_window = tk.Toplevel(self.root)
        quantity_window.title(f"Select Quantity - {product[3]}")
        quantity_window.geometry("300x200")
        quantity_window.configure(bg='#ecf0f1')
        
        # Product info
        tk.Label(quantity_window, text=product[3], font=('Arial', 12, 'bold'), 
                bg='#ecf0f1', fg='#2c3e50').pack(pady=(10, 5))
        tk.Label(quantity_window, text=f"Variant: {current_variant[2]}", 
                font=('Arial', 10), bg='#ecf0f1').pack(pady=(0, 5))
        tk.Label(quantity_window, text=f"Price: ₱{current_variant[3]:,.2f} each", 
                font=('Arial', 11, 'bold'), bg='#ecf0f1', fg='#e74c3c').pack(pady=(0, 10))
        tk.Label(quantity_window, text=f"Available Stock: {current_variant[4]}", 
                font=('Arial', 10), bg='#ecf0f1', fg='#27ae60').pack(pady=(0, 15))
        
        # Quantity selection
        tk.Label(quantity_window, text="Quantity:", font=('Arial', 11), 
                bg='#ecf0f1').pack()
        
        # Create a frame for quantity controls
        qty_frame = tk.Frame(quantity_window, bg='#ecf0f1')
        qty_frame.pack(pady=10)
        
        qty_var = tk.StringVar(value="1")
        qty_entry = tk.Entry(qty_frame, textvariable=qty_var, width=8, 
                            font=('Arial', 12), justify='center')
        qty_entry.pack(side='left', padx=5)
        
        # Quantity buttons
        def adjust_qty(change):
            try:
                current = int(qty_var.get())
                new_qty = current + change
                if new_qty < 1:
                    new_qty = 1
                if new_qty > current_variant[4]:
                    new_qty = current_variant[4]
                    self.show_auto_close_notification(f"Maximum stock is {current_variant[4]}!", "info")
                qty_var.set(str(new_qty))
            except ValueError:
                qty_var.set("1")
        
        tk.Button(qty_frame, text="-", font=('Arial', 12, 'bold'), width=3,
                 command=lambda: adjust_qty(-1)).pack(side='left', padx=2)
        tk.Button(qty_frame, text="+", font=('Arial', 12, 'bold'), width=3,
                 command=lambda: adjust_qty(1)).pack(side='left', padx=2)
        
        # Add to cart button
        def add_with_quantity():
            try:
                quantity = int(qty_var.get())
                if quantity <= 0:
                    self.show_auto_close_notification("Quantity must be at least 1!", "info")
                    return
                
                if quantity > current_variant[4]:
                    self.show_auto_close_notification(f"Only {current_variant[4]} available in stock!", "info")
                    return
                
                self.add_to_cart_with_quantity(product, current_variant, quantity)
                quantity_window.destroy()
                
            except ValueError:
                self.show_auto_close_notification("Please enter a valid number!", "info")
        
        tk.Button(quantity_window, text="ADD TO CART", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', width=20, command=add_with_quantity).pack(pady=10)
        
        # Cancel button
        tk.Button(quantity_window, text="Cancel", font=('Arial', 10),
                 bg='#95a5a6', fg='white', command=quantity_window.destroy).pack()
    
    def add_to_cart_with_quantity(self, product, variant, quantity):
        """Add item to cart with specified quantity"""
        # Refresh variant data from database to ensure we have latest stock
        variants = self.db.get_product_variants(product[0])
        current_variant = next((v for v in variants if v[0] == variant[0]), None)
        
        if not current_variant:
            self.show_auto_close_notification("Product variant not found!", "info")
            return
        
        if current_variant[4] < quantity:
            messagebox.showwarning("Insufficient Stock", 
                                 f"Only {current_variant[4]} available in stock!")
            return
        
        # Check if item already in cart
        for item in self.cart:
            if item['variant_id'] == current_variant[0]:
                new_total = item['quantity'] + quantity
                if new_total <= current_variant[4]:
                    item['quantity'] = new_total
                    self.update_cart_display()
                    self.show_auto_close_notification(
                        f"Added {quantity} more {product[3]} to cart!\nTotal now: {new_total}", 
                        "cart"
                    )
                    return
                else:
                    messagebox.showwarning("Stock Limit", 
                                         f"Cannot add {quantity} more. Only {current_variant[4] - item['quantity']} available!")
                    return
        
        # Add new item to cart
        self.cart.append({
            'variant_id': current_variant[0],
            'product_name': product[3],
            'variant_name': current_variant[2],
            'price': current_variant[3],
            'quantity': quantity,
            'stock': current_variant[4]
        })
        
        self.update_cart_display()
        self.show_auto_close_notification(
            f"{quantity} x {product[3]} added to cart!\nTotal: ₱{current_variant[3] * quantity:,.2f}", 
            "cart"
        )
    
    def show_admin_add_variant(self, product):
        """Show add variant form directly from product card (admin only)"""
        from tkinter import simpledialog
        
        # Ask for admin password (simple security)
        password = simpledialog.askstring("Admin Access", "Enter admin password:", show='*')
        if password != "admin123":  # Simple password, you can change this
            self.show_auto_close_notification("Access denied!", "info")
            return
        
        win = tk.Toplevel(self.root)
        win.title(f"Add Variant to {product[3]}")
        win.geometry("300x250")
        
        tk.Label(win, text="Variant Name:").pack(pady=5)
        name_entry = tk.Entry(win, width=30)
        name_entry.pack(pady=5)
        
        tk.Label(win, text="Price:").pack(pady=5)
        price_entry = tk.Entry(win, width=30)
        price_entry.pack(pady=5)
        
        tk.Label(win, text="Stock:").pack(pady=5)
        stock_entry = tk.Entry(win, width=30)
        stock_entry.pack(pady=5)
        
        def save_variant():
            variant_name = name_entry.get().strip()
            price_text = price_entry.get().strip()
            stock_text = stock_entry.get().strip()
            
            if not variant_name or not price_text or not stock_text:
                self.show_auto_close_notification("Please fill all fields!", "info")
                return
            
            try:
                price = float(price_text)
                stock = int(stock_text)
                
                self.db.add_variant(product[0], variant_name, price, stock)
                win.destroy()
                
                # Refresh the current view
                if hasattr(self, 'current_department'):
                    if self.current_department == "All":
                        self.show_all_products()
                    else:
                        products = self.db.get_products_by_department(self.current_department)
                        self.display_products(products)
                
                self.show_auto_close_notification("Variant added successfully!", "success")
                
            except ValueError:
                self.show_auto_close_notification("Please enter valid numbers!", "info")
            except Exception as e:
                self.show_auto_close_notification(f"Failed to save variant: {str(e)}", "info")
        
        tk.Button(win, text="SAVE VARIANT", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', command=save_variant).pack(pady=15)
        tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def show_auto_close_notification(self, message, notification_type="info"):
        """Show a notification that auto-closes after 1.5 seconds"""
        notification_window = tk.Toplevel(self.root)
        notification_window.title("Notification")
        notification_window.geometry("300x100")
        
        if notification_type == "cart":
            notification_window.configure(bg='#2ecc71')
            title = "✓ ADDED TO CART"
        elif notification_type == "success":
            notification_window.configure(bg='#27ae60')
            title = "✓ SUCCESS"
        else:
            notification_window.configure(bg='#3498db')
            title = "ℹ️ INFORMATION"
        
        notification_window.attributes('-topmost', True)
        
        # Center the window
        notification_window.update_idletasks()
        width = notification_window.winfo_width()
        height = notification_window.winfo_height()
        x = (notification_window.winfo_screenwidth() // 2) - (width // 2)
        y = (notification_window.winfo_screenheight() // 2) - (height // 2)
        notification_window.geometry(f'{width}x{height}+{x}+{y}')
        
        tk.Label(notification_window, text=title, 
                font=('Arial', 12, 'bold'), fg='white', bg=notification_window['bg']).pack(expand=True)
        tk.Label(notification_window, text=message, 
                font=('Arial', 10), fg='white', bg=notification_window['bg']).pack()
        
        # Auto-close after 1.5 seconds
        notification_window.after(1500, notification_window.destroy)

    def show_variants(self, product):
        win = tk.Toplevel(self.root)
        win.title(f"Variants - {product[3]}")
        win.geometry("500x400")
        win.configure(bg='#ecf0f1')
        
        tk.Label(win, text=f"Select Variant for:", font=('Arial', 14, 'bold'), 
                bg='#ecf0f1', fg='#2c3e50').pack(pady=(10, 5))
        tk.Label(win, text=f"{product[3]}", font=('Arial', 12, 'bold'), 
                bg='#ecf0f1', fg='#3498db').pack(pady=(0, 15))
        
        variants = self.db.get_product_variants(product[0])
        
        if not variants:
            tk.Label(win, text="No variants available", font=('Arial', 12), 
                    bg='#ecf0f1').pack(expand=True)
            return
        
        # Create a canvas for scrolling
        canvas = tk.Canvas(win, bg='#ecf0f1')
        scrollbar = ttk.Scrollbar(win, orient='vertical', command=canvas.yview)
        variants_frame = tk.Frame(canvas, bg='#ecf0f1')
        
        variants_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=variants_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for variant in variants:
            frame = tk.Frame(variants_frame, bg='white', relief='solid', bd=1)
            frame.pack(fill='x', padx=10, pady=5)
            
            # Variant info
            info_frame = tk.Frame(frame, bg='white')
            info_frame.pack(side='left', fill='both', expand=True, padx=10, pady=10)
            
            tk.Label(info_frame, text=variant[2], font=('Arial', 11, 'bold'), 
                    bg='white').pack(anchor='w')
            tk.Label(info_frame, text=f"₱{variant[3]:,.2f}", font=('Arial', 12, 'bold'), 
                    bg='white', fg='#e74c3c').pack(anchor='w', pady=2)
            
            # Stock indicator
            stock_text = f"Stock: {variant[4]}"
            stock_color = '#2ecc71' if variant[4] > 10 else '#f39c12' if variant[4] > 0 else '#e74c3c'
            tk.Label(info_frame, text=stock_text, font=('Arial', 9, 'bold'), 
                    bg='white', fg=stock_color).pack(anchor='w')
            
            # Add to Cart button
            button_frame = tk.Frame(frame, bg='white')
            button_frame.pack(side='right', padx=10, pady=10)
            
            tk.Button(button_frame, text="🛒 ADD TO CART", font=('Arial', 10, 'bold'),
                     bg='#2ecc71', fg='white', width=15,
                     command=lambda v=variant, p=product, w=win: self.ask_quantity_from_variants(v, p, w)).pack()
        
        canvas.pack(side='left', fill='both', expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
    
    def ask_quantity_from_variants(self, variant, product, variant_window=None):
        """Ask quantity when adding from variants window"""
        # Refresh variant data
        variants = self.db.get_product_variants(product[0])
        current_variant = next((v for v in variants if v[0] == variant[0]), None)
        
        if not current_variant:
            self.show_auto_close_notification("Product variant not found!", "info")
            return
        
        if current_variant[4] <= 0:
            messagebox.showwarning("Out of Stock", f"Sorry, {current_variant[2]} is out of stock!")
            return
        
        # Create quantity selection window
        quantity_window = tk.Toplevel(self.root)
        quantity_window.title(f"Select Quantity - {product[3]}")
        quantity_window.geometry("300x380")
        quantity_window.configure(bg='#ecf0f1')
        
        # Product info
        tk.Label(quantity_window, text=product[3], font=('Arial', 12, 'bold'), 
                bg='#ecf0f1', fg='#2c3e50').pack(pady=(10, 5))
        tk.Label(quantity_window, text=f"Variant: {current_variant[2]}", 
                font=('Arial', 10), bg='#ecf0f1').pack(pady=(0, 5))
        tk.Label(quantity_window, text=f"Price: ₱{current_variant[3]:,.2f} each", 
                font=('Arial', 11, 'bold'), bg='#ecf0f1', fg='#e74c3c').pack(pady=(0, 10))
        tk.Label(quantity_window, text=f"Available Stock: {current_variant[4]}", 
                font=('Arial', 10), bg='#ecf0f1', fg='#27ae60').pack(pady=(0, 15))
        
        # Quantity selection
        tk.Label(quantity_window, text="Quantity:", font=('Arial', 11), 
                bg='#ecf0f1').pack()
        
        # Create a frame for quantity controls
        qty_frame = tk.Frame(quantity_window, bg='#ecf0f1')
        qty_frame.pack(pady=10)
        
        qty_var = tk.StringVar(value="1")
        qty_entry = tk.Entry(qty_frame, textvariable=qty_var, width=8, 
                            font=('Arial', 12), justify='center')
        qty_entry.pack(side='left', padx=5)
        
        # Quantity buttons
        def adjust_qty(change):
            try:
                current = int(qty_var.get())
                new_qty = current + change
                if new_qty < 1:
                    new_qty = 1   
                if new_qty > current_variant[4]:
                    new_qty = current_variant[4]
                    self.show_auto_close_notification(f"Maximum stock is {current_variant[4]}!", "info")
                qty_var.set(str(new_qty))
            except ValueError:
                qty_var.set("1")
        
        tk.Button(qty_frame, text="-", font=('Arial', 12, 'bold'), width=3,
                 command=lambda: adjust_qty(-1)).pack(side='left', padx=2)
        tk.Button(qty_frame, text="+", font=('Arial', 12, 'bold'), width=3,
                 command=lambda: adjust_qty(1)).pack(side='left', padx=2)
        
        # Add to cart button
        def add_with_quantity():
            try:
                quantity = int(qty_var.get())
                if quantity <= 0:
                    self.show_auto_close_notification("Quantity must be at least 1!", "info")
                    return
                
                if quantity > current_variant[4]:
                    self.show_auto_close_notification(f"Only {current_variant[4]} available in stock!", "info")
                    return
                
                self.add_to_cart_with_quantity(product, current_variant, quantity)
                quantity_window.destroy()
                if variant_window:
                    variant_window.destroy()
                
            except ValueError:
                self.show_auto_close_notification("Please enter a valid number!", "info")
        
        tk.Button(quantity_window, text="ADD TO CART", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', width=20, command=add_with_quantity).pack(pady=10)
        
        # Cancel button
        tk.Button(quantity_window, text="Cancel", font=('Arial', 10),
                 bg='#95a5a6', fg='white', command=quantity_window.destroy).pack()
    
    def update_cart_display(self):
        total_items = sum(item['quantity'] for item in self.cart)
        total_amount = sum(item['price'] * item['quantity'] for item in self.cart)
        
        self.cart_items_label.config(text=f"Items: {total_items}")
        self.cart_total_label.config(text=f"Total: ₱{total_amount:,.2f}")
    
    def view_cart(self):
        if not self.cart:
            messagebox.showinfo("Cart", "Your cart is empty!")
            return
        
        self.cart_window = tk.Toplevel(self.root)
        self.cart_window.title("Shopping Cart")
        self.cart_window.geometry("500x400")
        self.cart_window.configure(bg='#ecf0f1')
        
        # Cart items
        cart_listbox = tk.Listbox(self.cart_window, font=('Arial', 11), height=15)
        cart_listbox.pack(fill='both', expand=True, padx=15, pady=15)
        
        for item in self.cart:
            item_text = f"{item['product_name']} - {item['variant_name']} | ₱{item['price']:,.2f} x {item['quantity']} = ₱{item['price'] * item['quantity']:,.2f}"
            cart_listbox.insert(tk.END, item_text)
        
        total_amount = sum(item['price'] * item['quantity'] for item in self.cart)
        tk.Label(self.cart_window, text=f"TOTAL: ₱{total_amount:,.2f}", font=('Arial', 14, 'bold'), 
                fg='#e74c3c', bg='#ecf0f1').pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(self.cart_window, bg='#ecf0f1')
        button_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Button(button_frame, text="Remove Selected", font=('Arial', 10),
                 bg='#e74c3c', fg='white', command=lambda: self.remove_from_cart(cart_listbox, self.cart_window)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Clear Cart", font=('Arial', 10),
                 bg='#f39c12', fg='white', command=lambda: self.clear_cart(self.cart_window)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Checkout", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', command=lambda: self.checkout(self.cart_window)).pack(side='right', padx=5)
    
    def remove_from_cart(self, listbox, window):
        selection = listbox.curselection()
        if not selection:
            messagebox.showwarning("Selection", "Please select an item to remove!")
            return
        
        index = selection[0]
        if 0 <= index < len(self.cart):
            removed_item = self.cart.pop(index)
            listbox.delete(index)
            self.update_cart_display()
            self.show_auto_close_notification(f"{removed_item['product_name']} removed from cart!", "success")
            
            if not self.cart:
                window.destroy()
    
    def clear_cart(self, window):
        if not self.cart:
            return
            
        if messagebox.askyesno("Clear Cart", "Are you sure you want to clear your cart?"):
            self.cart.clear()
            self.update_cart_display()
            window.destroy()
            self.show_auto_close_notification("Your cart has been cleared!", "success")
    
    def checkout(self, cart_window):
        """Process checkout - will auto-close cart window when checkout is done"""
        if not self.cart:
            messagebox.showwarning("Empty Cart", "Your cart is empty!")
            return
        
        checkout_window = tk.Toplevel(self.root)
        checkout_window.title("Checkout")
        checkout_window.geometry("400x350")
        checkout_window.configure(bg='#ecf0f1')
        
        tk.Label(checkout_window, text="Customer Name:", font=('Arial', 11), bg='#ecf0f1').pack(pady=10)
        name_entry = tk.Entry(checkout_window, font=('Arial', 11), width=30)
        name_entry.pack(pady=5)
        
        total_amount = sum(item['price'] * item['quantity'] for item in self.cart)
        tk.Label(checkout_window, text=f"Total Amount: ₱{total_amount:,.2f}", font=('Arial', 14, 'bold'), 
                fg='#e74c3c', bg='#ecf0f1').pack(pady=15)
        
        tk.Label(checkout_window, text="Amount Paid:", font=('Arial', 11), bg='#ecf0f1').pack(pady=10)
        payment_var = tk.StringVar()
        payment_entry = tk.Entry(checkout_window, textvariable=payment_var, font=('Arial', 11), width=30)
        payment_entry.pack(pady=5)
        payment_entry.focus()
        
        change_label = tk.Label(checkout_window, text="Change: ₱0.00", font=('Arial', 12), bg='#ecf0f1')
        change_label.pack(pady=10)
        
        def calculate_change():
            try:
                payment_text = payment_var.get().strip()
                if payment_text:
                    payment_amount = float(payment_text)
                    change = payment_amount - total_amount
                    if change >= 0:
                        change_label.config(text=f"Change: ₱{change:,.2f}", fg='#2ecc71')
                    else:
                        change_label.config(text=f"Short: ₱{abs(change):,.2f}", fg='#e74c3c')
            except ValueError:
                change_label.config(text="Invalid amount", fg='#e74c3c')
        
        payment_var.trace_add('write', lambda *args: calculate_change())
        
        def process_payment():
            customer_name = name_entry.get().strip()
            payment_text = payment_var.get().strip()
            
            if not customer_name:
                messagebox.showwarning("Input", "Please enter customer name!")
                return
            
            if not payment_text:
                messagebox.showwarning("Input", "Please enter payment amount!")
                return
            
            try:
                payment_amount = float(payment_text)
                change = payment_amount - total_amount
                
                if payment_amount < total_amount:
                    messagebox.showerror("Insufficient Payment", f"Payment insufficient! Need ₱{abs(change):,.2f} more.")
                    return
                
                # Generate receipt and process transaction
                self.generate_receipt(customer_name, total_amount, payment_amount, change)
                
                # Close checkout window
                checkout_window.destroy()
                
                # Auto-close cart window after checkout
                if cart_window and cart_window.winfo_exists():
                    cart_window.destroy()
                
            except ValueError:
                messagebox.showwarning("Input Error", "Please enter a valid payment amount!")
        
        tk.Button(checkout_window, text="PROCEED TO PAYMENT", font=('Arial', 12, 'bold'),
                 bg='#2ecc71', fg='white', command=process_payment).pack(pady=15)
        tk.Button(checkout_window, text="CANCEL", font=('Arial', 11),
                 bg='#f39c12', fg='white', command=checkout_window.destroy).pack()

    def generate_receipt(self, customer_name, total_amount, payment_amount, change):
        receipt_no = f"RCP{datetime.now().strftime('%Y%m%d%H%M%S')}"
        current_date = datetime.now().strftime('%B %d, %Y')
        current_time = datetime.now().strftime('%I:%M:%S %p')
        
        # Calculate VAT (12%)
        vat_amount = total_amount * 0.12
        subtotal = total_amount - vat_amount
        
        # Format items for receipt
        items_lines = []
        for i, item in enumerate(self.cart, 1):
            item_total = item['price'] * item['quantity']
            item_line = f"{i:2d}. {item['product_name'][:20]:<20} {item['quantity']:>3} x ₱{item['price']:>7,.2f}"
            items_lines.append(item_line)
            items_lines.append(f"     {item['variant_name'][:25]:<25} ₱{item_total:>8,.2f}")
        
        items_text = "\n".join(items_lines)
        
        # Create professional receipt format
        receipt = f"""
{'=' * 50}
{'HARDWARE & CONSTRUCTION SUPPLIES'.center(50)}
{'OFFICIAL SALES RECEIPT'.center(50)}
{'=' * 50}
Date: {current_date}
Time: {current_time}
Receipt#: {receipt_no}
Cashier: System
Customer: {customer_name}
{'-' * 50}
{'QTY DESCRIPTION':<30} {'AMOUNT':>18}
{'-' * 50}
{items_text}
{'-' * 50}
{'SUBTOTAL:':<40} ₱{subtotal:>8,.2f}
{'VAT (12%):':<40} ₱{vat_amount:>8,.2f}
{'=' * 50}
{'TOTAL:':<40} ₱{total_amount:>8,.2f}
{'CASH:':<40} ₱{payment_amount:>8,.2f}
{'CHANGE:':<40} ₱{change:>8,.2f}
{'=' * 50}
{'VAT REG TIN: 123-456-789-000'.center(50)}
{'SN: HCS-2024-001'.center(50)}
{' ' * 50}
{'THANK YOU FOR SHOPPING WITH US!'.center(50)}
{' ' * 50}
{'* Items can be exchanged within 7 days *'.center(50)}
{'* with original receipt and tags *'.center(50)}
{'=' * 50}
"""
        
        # Save sale record
        self.db.add_sale(receipt_no, customer_name, total_amount, payment_amount, change, 
                        datetime.now().strftime('%Y-%m-%d %H:%M:%S'), items_text)
        
        # Update stock
        for item in self.cart:
            self.db.update_stock(item['variant_id'], item['quantity'])
        
        # Create receipt window
        receipt_window = tk.Toplevel(self.root)
        receipt_window.title("Official Receipt")
        receipt_window.geometry("500x700")
        receipt_window.configure(bg='white')
        
        # Store reference to this window for auto-return
        self.receipt_window = receipt_window
        
        # Receipt frame with paper-like appearance
        receipt_frame = tk.Frame(receipt_window, bg='white', relief='sunken', bd=2)
        receipt_frame.pack(padx=20, pady=20, fill='both', expand=True)
        
        receipt_display = scrolledtext.ScrolledText(receipt_frame, font=('Courier New', 9), 
                                                   width=58, height=40, bg='white', fg='black',
                                                   relief='flat', bd=0, wrap='word')
        receipt_display.insert('1.0', receipt)
        receipt_display.config(state='disabled')
        receipt_display.pack(padx=10, pady=10, fill='both', expand=True)
        
        # Button frame
        button_frame = tk.Frame(receipt_window, bg='white')
        button_frame.pack(pady=10)
        
        def save_and_return():
            self.save_receipt(receipt, receipt_no)
            receipt_window.destroy()
            self.show_welcome()  # Return to welcome screen
        
        def close_and_return():
            receipt_window.destroy()
            self.show_welcome()  # Return to welcome screen
        
        tk.Button(button_frame, text="🖨️ PRINT", font=('Arial', 10, 'bold'),
                 bg='#2c3e50', fg='white', 
                 command=lambda: self.simulate_print(receipt)).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="💾 SAVE", font=('Arial', 10, 'bold'),
                 bg='#27ae60', fg='white', 
                 command=save_and_return).pack(side='left', padx=5)  # Updated to call save_and_return
        
        tk.Button(button_frame, text="CLOSE", font=('Arial', 10),
                 bg='#95a5a6', fg='white', 
                 command=close_and_return).pack(side='left', padx=5)  # Updated to call close_and_return
        
        # Show auto-closing success notification
        self.show_auto_close_notification(
            f"Sale processed successfully!\nReceipt No: {receipt_no}\nTotal: ₱{total_amount:,.2f}",
            "success"
        )
        
        # Clear cart after successful checkout
        self.cart.clear()
        self.update_cart_display()
        
        # Set up auto-return after 10 seconds if user doesn't interact
        receipt_window.after(10000, lambda: self.auto_return_from_receipt(receipt_window))

    def auto_return_from_receipt(self, receipt_window):
        """Auto return to welcome screen from receipt window"""
        if receipt_window and receipt_window.winfo_exists():
            receipt_window.destroy()
        self.show_welcome()
        self.show_auto_close_notification("Returned to main menu.", "info")

    def simulate_print(self, receipt_text):
        """Simulate printing functionality with auto-return"""
        print_window = tk.Toplevel(self.root)
        print_window.title("Print Preview")
        print_window.geometry("400x200")
        print_window.configure(bg='#ecf0f1')
        
        tk.Label(print_window, text="🖨️ PRINTING RECEIPT", font=('Arial', 14, 'bold'), 
                bg='#ecf0f1', fg='#2c3e50').pack(pady=20)
        
        # Simulate printing progress
        progress = ttk.Progressbar(print_window, orient='horizontal', length=300, mode='determinate')
        progress.pack(pady=10)
        progress['maximum'] = 100
        
        status_label = tk.Label(print_window, text="Preparing print...", font=('Arial', 10), 
                               bg='#ecf0f1', fg='#7f8c8d')
        status_label.pack(pady=10)
        
        def update_progress():
            for i in range(101):
                progress['value'] = i
                if i < 25:
                    status_label.config(text="Connecting to printer...")
                elif i < 50:
                    status_label.config(text="Processing receipt data...")
                elif i < 75:
                    status_label.config(text="Sending to printer...")
                else:
                    status_label.config(text="Printing completed!")
                print_window.update()
                print_window.after(20)
            
            print_window.after(1000, print_window.destroy)
            self.show_auto_close_notification("Receipt has been printed successfully!", "success")
            
            # Auto-return to welcome after printing
            if hasattr(self, 'receipt_window') and self.receipt_window.winfo_exists():
                self.receipt_window.destroy()
            self.show_welcome()
        
        print_window.after(500, update_progress)

    def save_receipt(self, receipt_text, receipt_no):
        """Save receipt to file"""
        filename = f"receipt_{receipt_no}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(receipt_text)
            self.show_auto_close_notification(f"Receipt saved as:\n{filename}", "success")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save receipt:\n{str(e)}")
    
    def search_products(self, *args):
        term = self.search_var.get()
        if not term:
            if hasattr(self, 'current_department'):
                if self.current_department == "All": 
                    self.show_all_products()
                else: 
                    self.show_department(self.current_department)
            return
        
        products = self.db.search_products(term, getattr(self, 'current_department', "All"))
        self.display_products(products)
    
    def filter_by_department(self, event=None):
        dept = self.dept_var.get()
        self.update_category_filter(dept)
        
        if dept == "All":
            self.current_department = "All"
            products = self.db.get_products_by_department("All")
        else:
            self.current_department = dept
            products = self.db.get_products_by_department(dept)
        
        self.display_products(products)
    
    def filter_by_category(self, event=None):
        category = self.category_var.get()
        if category == "All":
            self.filter_by_department()
            return
        
        dept = self.dept_var.get()
        if dept == "All":
            products = self.db.get_products_by_category(category, "All")
        else:
            products = self.db.get_products_by_category(category, dept)
        
        self.display_products(products)
    
    def clear_products_frame(self):
        for widget in self.products_frame.winfo_children():
            widget.destroy()

    # ============ ENHANCED ADMIN PANEL METHODS ============
    def show_admin_panel(self):
        win = tk.Toplevel(self.root)
        win.title("Admin Panel")
        win.geometry("1000x550")
        
        # SEARCH AND FILTER FRAME AT TOP
        search_frame = tk.Frame(win, bg='#ecf0f1')
        search_frame.pack(fill='x', padx=10, pady=10)
        
        # Search by name
        tk.Label(search_frame, text="🔍 Search Product:", font=('Arial', 10, 'bold'), 
                 bg='#ecf0f1').grid(row=0, column=0, sticky='w', padx=(0, 5))
        self.admin_search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.admin_search_var, 
                               width=30, font=('Arial', 10))
        search_entry.grid(row=0, column=1, padx=5)
        self.admin_search_var.trace_add('write', lambda *args: self.search_admin_products(admin_tree))
        
        # Filter by department
        tk.Label(search_frame, text="Filter Dept:", font=('Arial', 10, 'bold'), 
                 bg='#ecf0f1').grid(row=0, column=2, sticky='w', padx=(20, 5))
        self.admin_dept_var = tk.StringVar(value="All")
        dept_combo = ttk.Combobox(search_frame, textvariable=self.admin_dept_var, 
                                  values=['All', 'Hardware', 'Construction'], 
                                  state='readonly', width=12)
        dept_combo.grid(row=0, column=3, padx=5)
        dept_combo.bind('<<ComboboxSelected>>', 
                        lambda e: self.filter_admin_by_department(admin_tree))
        
        # Filter by category
        tk.Label(search_frame, text="Category:", font=('Arial', 10, 'bold'), 
                 bg='#ecf0f1').grid(row=0, column=4, sticky='w', padx=(20, 5))
        self.admin_cat_var = tk.StringVar(value="All")
        self.admin_cat_combo = ttk.Combobox(search_frame, textvariable=self.admin_cat_var, 
                                           values=['All'], state='readonly', width=15)
        self.admin_cat_combo.grid(row=0, column=5, padx=5)
        self.admin_cat_combo.bind('<<ComboboxSelected>>', 
                                  lambda e: self.filter_admin_by_category(admin_tree))
        
        # Clear filters button
        tk.Button(search_frame, text="Clear Filters", font=('Arial', 9),
                  bg='#95a5a6', fg='white', 
                  command=lambda: self.clear_admin_filters(admin_tree)).grid(row=0, column=6, padx=(20, 0))
        
        # Buttons for actions
        button_frame = tk.Frame(win)
        button_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        tk.Button(button_frame, text="➕ ADD PRODUCT", font=('Arial', 10, 'bold'),
                  bg='#2ecc71', fg='white', 
                  command=lambda: self.show_add_product_form(win)).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="🔄 REFRESH", font=('Arial', 10, 'bold'),
                  bg='#3498db', fg='white', 
                  command=lambda: self.refresh_admin_table(admin_tree)).pack(side='left', padx=5)
        
        # Treeview with scrollbars
        tree_frame = tk.Frame(win)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Create Treeview with columns
        admin_tree = ttk.Treeview(tree_frame, columns=('ID', 'Department', 'Category', 'Name', 
                                                      'Description', 'Variants'), show='headings', height=15)
        
        # Define columns
        columns = [('ID', 40), ('Department', 100), ('Category', 100), 
                   ('Name', 180), ('Description', 250), ('Variants', 70)]
        
        for col, width in columns:
            admin_tree.heading(col, text=col)
            admin_tree.column(col, width=width, minwidth=width)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=admin_tree.yview)
        h_scrollbar = ttk.Scrollbar(win, orient='horizontal', command=admin_tree.xview)
        admin_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        admin_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        # Action buttons at bottom
        action_frame = tk.Frame(win)
        action_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        tk.Button(action_frame, text="🛠️ MANAGE PRODUCT", font=('Arial', 10, 'bold'),
                  bg='#f39c12', fg='white', 
                  command=lambda: self.manage_variants(admin_tree, win)).pack(side='left', padx=5)
        
        tk.Button(action_frame, text="🗑️ DELETE PRODUCT", font=('Arial', 10, 'bold'),
                  bg='#e74c3c', fg='white', 
                  command=lambda: self.delete_selected_product(admin_tree)).pack(side='left', padx=5)
        
        # Statistics frame
        stats_frame = tk.Frame(win, bg='#2c3e50', relief='solid', bd=1)
        stats_frame.pack(fill='x', padx=10, pady=5)
        
        self.admin_stats_label = tk.Label(stats_frame, text="Products: 0 | Variants: 0", 
                                         font=('Arial', 10, 'bold'), fg='white', bg='#2c3e50')
        self.admin_stats_label.pack(pady=5)
        
        # Store reference to tree
        self.admin_tree = admin_tree
        
        # Load initial data
        self.load_admin_data(admin_tree)
        
        # Bind double-click to manage product
        admin_tree.bind('<Double-1>', lambda e: self.manage_variants(admin_tree, win))

    def load_admin_data(self, tree):
        """Load all products into admin tree"""
        for item in tree.get_children(): 
            tree.delete(item)
        
        # Get all products
        products = self.db.get_all_products_admin()
        
        total_variants = 0
        for product in products:
            tree.insert('', 'end', values=(product[0], product[1], product[2], 
                                          product[3], product[4], product[5]))
            total_variants += product[5]  # Add variant count
        
        # Update statistics
        self.admin_stats_label.config(
            text=f"Products: {len(products)} | Total Variants: {total_variants}"
        )
        
        # Update category filter
        self.update_admin_category_filter("All")

    def search_admin_products(self, tree):
        """Search products in admin panel"""
        search_term = self.admin_search_var.get().strip().lower()
        dept_filter = self.admin_dept_var.get()
        cat_filter = self.admin_cat_var.get()
        
        for item in tree.get_children():
            tree.delete(item)
        
        # Get all products
        products = self.db.get_all_products_admin()
        
        total_variants = 0
        visible_count = 0
        for product in products:
            # Apply filters
            product_id, dept, category, name, description, variants = product
            
            # Check department filter
            if dept_filter != "All" and dept != dept_filter:
                continue
                
            # Check category filter
            if cat_filter != "All" and category != cat_filter:
                continue
                
            # Check search term
            if search_term:
                search_in = f"{name} {category} {description}".lower()
                if search_term not in search_in:
                    continue
            
            # Add to tree if passes all filters
            tree.insert('', 'end', values=(product_id, dept, category, name, 
                                          description, variants))
            total_variants += variants
            visible_count += 1
        
        # Update statistics
        self.admin_stats_label.config(
            text=f"Showing: {visible_count} products | Total Variants: {total_variants}"
        )

    def filter_admin_by_department(self, tree):
        """Filter admin products by department"""
        dept = self.admin_dept_var.get()
        
        # Update category filter based on department
        self.update_admin_category_filter(dept)
        
        # Trigger search to apply filter
        self.search_admin_products(tree)

    def update_admin_category_filter(self, department):
        """Update category filter combobox based on selected department"""
        if department == "All":
            categories = self.db.get_categories_by_department("All")
        else:
            categories = self.db.get_categories_by_department(department)
        
        # Update combobox values
        self.admin_cat_combo['values'] = ["All"] + sorted(categories)
        self.admin_cat_var.set("All")

    def filter_admin_by_category(self, tree):
        """Filter admin products by category"""
        # Trigger search to apply filter
        self.search_admin_products(tree)

    def clear_admin_filters(self, tree):
        """Clear all search filters"""
        self.admin_search_var.set("")
        self.admin_dept_var.set("All")
        self.admin_cat_var.set("All")
        self.search_admin_products(tree)

    def refresh_admin_table(self, tree):
        """Refresh admin table data"""
        self.clear_admin_filters(tree)
        self.show_auto_close_notification("Product data refreshed!", "success")

    # ============ ENHANCED ADD PRODUCT FORM WITH VARIANTS ============
    def show_add_product_form(self, parent):
        win = tk.Toplevel(parent)
        win.title("Add Product")
        win.geometry("450x600")  # Increased height for multiple variants
        
        tk.Label(win, text="ADD NEW PRODUCT", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Product details frame
        product_frame = tk.Frame(win)
        product_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(product_frame, text="Department:").grid(row=0, column=0, sticky='w', pady=5)
        dept_var = tk.StringVar()
        dept_combo = ttk.Combobox(product_frame, textvariable=dept_var, 
                                 values=['Hardware', 'Construction'], 
                                 state='readonly', width=25)
        dept_combo.grid(row=0, column=1, pady=5, padx=10)
        dept_var.set('Hardware')
        
        tk.Label(product_frame, text="Category:").grid(row=1, column=0, sticky='w', pady=5)
        category_entry = tk.Entry(product_frame, width=28)
        category_entry.grid(row=1, column=1, pady=5, padx=10)
        
        tk.Label(product_frame, text="Product Name:").grid(row=2, column=0, sticky='w', pady=5)
        name_entry = tk.Entry(product_frame, width=28)
        name_entry.grid(row=2, column=1, pady=5, padx=10)
        
        tk.Label(product_frame, text="Description:").grid(row=3, column=0, sticky='nw', pady=5)
        desc_text = tk.Text(product_frame, height=4, width=28)
        desc_text.grid(row=3, column=1, pady=5, padx=10)
        
        # Variants section
        variants_frame = tk.LabelFrame(win, text="Product Variants", font=('Arial', 11, 'bold'))
        variants_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Variants listbox with scrollbar
        listbox_frame = tk.Frame(variants_frame)
        listbox_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        tk.Label(listbox_frame, text="Variants List:").pack(anchor='w')
        
        # Scrollbar for variants list
        variants_listbox = tk.Listbox(listbox_frame, height=5, font=('Arial', 10))
        variants_listbox.pack(side='left', fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(listbox_frame, orient='vertical')
        scrollbar.pack(side='right', fill='y')
        variants_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=variants_listbox.yview)
        
        # Add variant button
        tk.Button(variants_frame, text="➕ ADD VARIANT", font=('Arial', 10, 'bold'),
                  bg='#3498db', fg='white', command=lambda: self.add_variant_dialog(variants_listbox)).pack(pady=5)
        
        # Buttons frame at bottom
        buttons_frame = tk.Frame(win)
        buttons_frame.pack(fill='x', padx=20, pady=10)
        
        def save_product():
            # Validate product fields
            if not dept_var.get() or not category_entry.get().strip() or not name_entry.get().strip():
                self.show_auto_close_notification("Please fill all required product fields!", "info")
                return
            
            # Get all variants from listbox
            variants = []
            for i in range(variants_listbox.size()):
                variant_str = variants_listbox.get(i)
                # Parse variant string: "Variant Name - Price: ₱XXX.XX - Stock: XX"
                parts = variant_str.split(" - ")
                if len(parts) >= 3:
                    variant_name = parts[0].strip()
                    price_str = parts[1].replace("Price: ₱", "").strip()
                    stock_str = parts[2].replace("Stock:", "").strip()
                    
                    try:
                        price = float(price_str.replace(',', ''))
                        stock = int(stock_str)
                        variants.append((variant_name, price, stock))
                    except ValueError:
                        self.show_auto_close_notification(f"Invalid variant data: {variant_str}", "info")
                        return
            
            # If no variants, add a default one
            if not variants:
                variants.append(("Standard", 0.00, 0))
            
            try:
                # Add product to database
                product_id = self.db.add_product(
                    dept_var.get(), 
                    category_entry.get().strip(), 
                    name_entry.get().strip(), 
                    desc_text.get('1.0', 'end-1c').strip()
                )
                
                # Add all variants
                for variant_name, price, stock in variants:
                    self.db.add_variant(product_id, variant_name, price, stock)
                
                win.destroy()
                
                # Refresh the admin panel
                self.refresh_admin_table(self.admin_tree)
                
                # Refresh the current product view if in shopping mode
                if hasattr(self, 'current_department'):
                    if self.current_department == "All":
                        self.show_all_products()
                    else:
                        products = self.db.get_products_by_department(self.current_department)
                        self.display_products(products)
                
                # Show success message
                self.show_auto_close_notification(
                    f"Product '{name_entry.get().strip()}' added with {len(variants)} variant(s)!",
                    "success"
                )
                
            except Exception as e:
                self.show_auto_close_notification(f"Failed to save product: {str(e)}", "info")
        
        tk.Button(buttons_frame, text="✅ SAVE PRODUCT", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', command=save_product).pack(side='left', padx=5)
        tk.Button(buttons_frame, text="❌ CANCEL", font=('Arial', 11),
                 bg='#e74c3c', fg='white', command=win.destroy).pack(side='right', padx=5)

    def add_variant_dialog(self, variants_listbox):
        """Show dialog to add a variant to the list"""
        win = tk.Toplevel(self.root)
        win.title("Add Variant")
        win.geometry("350x300")
        
        tk.Label(win, text="Variant Name:", font=('Arial', 11)).pack(pady=5)
        name_var = tk.StringVar()
        tk.Entry(win, textvariable=name_var, font=('Arial', 11), width=30).pack(pady=5)
        
        tk.Label(win, text="Price:", font=('Arial', 11)).pack(pady=5)
        price_var = tk.StringVar()
        tk.Entry(win, textvariable=price_var, font=('Arial', 11), width=30).pack(pady=5)
        
        tk.Label(win, text="Initial Stock:", font=('Arial', 11)).pack(pady=5)
        stock_var = tk.StringVar()
        tk.Entry(win, textvariable=stock_var, font=('Arial', 11), width=30).pack(pady=5)
        
        def add_variant():
            variant_name = name_var.get().strip()
            price_text = price_var.get().strip()
            stock_text = stock_var.get().strip()
            
            if not variant_name or not price_text or not stock_text:
                self.show_auto_close_notification("Please fill all variant fields!", "info")
                return
            
            try:
                price = float(price_text)
                stock = int(stock_text)
                
                # Add to listbox
                variant_str = f"{variant_name} - Price: ₱{price:,.2f} - Stock: {stock}"
                variants_listbox.insert(tk.END, variant_str)
                
                win.destroy()
                self.show_auto_close_notification("Variant added to list!", "success")
                
            except ValueError:
                self.show_auto_close_notification("Please enter valid numbers for price and stock!", "info")
        
        tk.Button(win, text="➕ ADD TO LIST", font=('Arial', 11, 'bold'),
                 bg='#3498db', fg='white', command=add_variant).pack(pady=15)
        tk.Button(win, text="Cancel", command=win.destroy).pack()

    def manage_variants(self, tree, parent):
        selection = tree.selection()
        if not selection: 
            self.show_auto_close_notification("Please select a product!", "info")
            return
        
        # Get product ID from the tree (first column)
        product_id = tree.item(selection[0], 'values')[0]
        
        # Get product details
        self.db.connect()
        self.db.cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = self.db.cursor.fetchone()
        
        if not product:
            self.show_auto_close_notification("Product not found!", "info")
            return
        
        win = tk.Toplevel(parent)
        win.title(f"Manage Variants - {product[3]}")
        win.geometry("500x400")
        
        tk.Button(win, text="Add New Variant", font=('Arial', 10, 'bold'),
                 bg='#2ecc71', fg='white', command=lambda: self.show_add_variant_form(win, product)).pack(pady=10)
        
        variants_tree = ttk.Treeview(win, columns=('Variant Name', 'Price', 'Stock'), show='headings', height=10)
        for col in ['Variant Name', 'Price', 'Stock']:
            variants_tree.heading(col, text=col)
            variants_tree.column(col, width=120)
        variants_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.load_variants_data(variants_tree, product[0])
        
        button_frame = tk.Frame(win)
        button_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(button_frame, text="EDIT", font=('Arial', 10),
                 bg='#f39c12', fg='white', command=lambda: self.edit_variant(variants_tree, product)).pack(side='left', padx=5)
        tk.Button(button_frame, text="DELETE", font=('Arial', 10),
                 bg='#e74c3c', fg='white', command=lambda: self.delete_variant(variants_tree, product[0])).pack(side='left', padx=5)
        
        self.current_variants_tree = variants_tree

    def load_variants_data(self, tree, product_id):
        for item in tree.get_children():
            tree.delete(item)
        
        variants = self.db.get_product_variants(product_id)
        for variant in variants:
            tree.insert('', 'end', values=(variant[2], f"₱{variant[3]:,.2f}", variant[4]))

    def show_add_variant_form(self, parent_window, product):
        win = tk.Toplevel(parent_window)
        win.title("Add Variant")
        win.geometry("300x250")
        
        tk.Label(win, text="Variant Name:").pack(pady=5)
        name_entry = tk.Entry(win, width=30)
        name_entry.pack(pady=5)
        
        tk.Label(win, text="Price:").pack(pady=5)
        price_entry = tk.Entry(win, width=30)
        price_entry.pack(pady=5)
        
        tk.Label(win, text="Stock:").pack(pady=5)
        stock_entry = tk.Entry(win, width=30)
        stock_entry.pack(pady=5)
        
        def save_variant():
            variant_name = name_entry.get().strip()
            price_text = price_entry.get().strip()
            stock_text = stock_entry.get().strip()
            
            if not variant_name or not price_text or not stock_text:
                self.show_auto_close_notification("Please fill all fields!", "info")
                return
            
            try:
                price = float(price_text)
                stock = int(stock_text)
                
                self.db.add_variant(product[0], variant_name, price, stock)
                win.destroy()
                
                # Refresh the variants tree
                if hasattr(self, 'current_variants_tree'):
                    self.load_variants_data(self.current_variants_tree, product[0])
                # Also refresh the admin panel to update variant count
                if hasattr(self, 'admin_tree'):
                    self.refresh_admin_table(self.admin_tree)
                    
                # Show success notification
                self.show_auto_close_notification("Variant added successfully!", "success")
                    
            except ValueError:
                self.show_auto_close_notification("Please enter valid numbers!", "info")
            except Exception as e:
                self.show_auto_close_notification(f"Failed to save variant: {str(e)}", "info")
        
        tk.Button(win, text="SAVE VARIANT", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', command=save_variant).pack(pady=15)
        tk.Button(win, text="Cancel", command=win.destroy).pack()

    def edit_variant(self, tree, product):
        selection = tree.selection()
        if not selection: 
            self.show_auto_close_notification("Please select a variant!", "info")
            return
        
        variant_name = tree.item(selection[0], 'values')[0]
        variants = self.db.get_product_variants(product[0])
        variant = next((v for v in variants if v[2] == variant_name), None)
        
        if not variant:
            self.show_auto_close_notification("Variant not found!", "info")
            return
        
        win = tk.Toplevel(self.root)
        win.title("Edit Variant")
        win.geometry("300x250")
        
        tk.Label(win, text="Variant Name:").pack(pady=5)
        name_var = tk.StringVar(value=variant[2])
        tk.Entry(win, textvariable=name_var, width=30).pack(pady=5)
        
        tk.Label(win, text="Price:").pack(pady=5)
        price_var = tk.StringVar(value=str(variant[3]))
        tk.Entry(win, textvariable=price_var, width=30).pack(pady=5)
        
        tk.Label(win, text="Stock:").pack(pady=5)
        stock_var = tk.StringVar(value=str(variant[4]))
        tk.Entry(win, textvariable=stock_var, width=30).pack(pady=5)
        
        def update_variant():
            try:
                new_name = name_var.get().strip()
                new_price = float(price_var.get().strip())
                new_stock = int(stock_var.get().strip())
                
                self.db.update_variant(variant[0], new_name, new_price, new_stock)
                win.destroy()
                
                # Refresh the variants tree
                if hasattr(self, 'current_variants_tree'):
                    self.load_variants_data(self.current_variants_tree, product[0])
                # Also refresh the admin panel
                if hasattr(self, 'admin_tree'):
                    self.refresh_admin_table(self.admin_tree)
                    
                # Show success notification
                self.show_auto_close_notification("Variant updated successfully!", "success")
                    
            except ValueError:
                self.show_auto_close_notification("Please enter valid numbers!", "info")
            except Exception as e:
                self.show_auto_close_notification(f"Failed to update variant: {str(e)}", "info")
        
        tk.Button(win, text="UPDATE VARIANT", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', command=update_variant).pack(pady=15)
        tk.Button(win, text="Cancel", command=win.destroy).pack()

    def delete_variant(self, tree, product_id):
        selection = tree.selection()
        if not selection: 
            self.show_auto_close_notification("Please select a variant!", "info")
            return
        
        variant_name = tree.item(selection[0], 'values')[0]
        variants = self.db.get_product_variants(product_id)
        variant = next((v for v in variants if v[2] == variant_name), None)
        
        if not variant:
            self.show_auto_close_notification("Variant not found!", "info")
            return
        
        if messagebox.askyesno("Confirm Delete", f"Delete variant '{variant_name}'?"):
            try:
                self.db.delete_variant(variant[0])
                tree.delete(selection[0])
                # Refresh admin panel to update variant count
                if hasattr(self, 'admin_tree'):
                    self.refresh_admin_table(self.admin_tree)
                # Show success notification
                self.show_auto_close_notification("Variant deleted successfully!", "success")
            except Exception as e:
                self.show_auto_close_notification(f"Failed to delete variant: {str(e)}", "info")

    def delete_selected_product(self, tree):
        selection = tree.selection()
        if not selection: 
            self.show_auto_close_notification("Please select a product!", "info")
            return
        
        product_id = tree.item(selection[0], 'values')[0]
        product_name = tree.item(selection[0], 'values')[3]
        
        if messagebox.askyesno("Confirm", f"Delete '{product_name}' and all its variants?"):
            self.db.delete_product(product_id)
            tree.delete(selection[0])
            # Refresh the admin panel
            self.refresh_admin_table(tree)
            # Show success notification
            self.show_auto_close_notification("Product deleted!", "success")

    def show_sales_history(self):
        win = tk.Toplevel(self.root)
        win.title("Sales History")
        win.geometry("700x400")
        
        sales_tree = ttk.Treeview(win, columns=('Receipt No', 'Customer', 'Total', 'Date'), show='headings', height=15)
        for col in ['Receipt No', 'Customer', 'Total', 'Date']:
            sales_tree.heading(col, text=col)
            sales_tree.column(col, width=150)
        sales_tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.load_sales_data(sales_tree)
        
        tk.Button(win, text="VIEW RECEIPT DETAILS", font=('Arial', 11, 'bold'),
                 bg='#3498db', fg='white', command=lambda: self.view_receipt_details(sales_tree)).pack(pady=10)
    
    def load_sales_data(self, tree):
        for item in tree.get_children():
            tree.delete(item)
        sales = self.db.get_sales_history()
        for sale in sales:
            tree.insert('', 'end', values=(sale[1], sale[2], f"₱{sale[3]:,.2f}", sale[4]))
    
    def view_receipt_details(self, tree):
        selection = tree.selection()
        if not selection:
            self.show_auto_close_notification("Please select a sale record!", "info")
            return
        
        receipt_no = tree.item(selection[0], 'values')[0]
        sale = self.db.get_sale_by_receipt(receipt_no)
        
        if sale:
            win = tk.Toplevel(self.root)
            win.title(f"Receipt - {sale[1]}")
            win.geometry("500x600")
            
            receipt_display = scrolledtext.ScrolledText(win, font=('Courier', 10), width=60, height=35)
            receipt_text = f"""
{'='*50}
          HARDWARE & CONSTRUCTION
              SALES RECEIPT
{'='*50}
Receipt No: {sale[1]}
Date: {sale[6]}
Customer: {sale[2]}
{'='*50}
ITEMS PURCHASED:
{sale[7]}
{'='*50}
TOTAL AMOUNT: ₱{sale[3]:,.2f}
AMOUNT PAID:  ₱{sale[4]:,.2f}
CHANGE:       ₱{sale[5]:,.2f}
{'='*50}"""
            
            receipt_display.insert('1.0', receipt_text)
            receipt_display.config(state='disabled')
            receipt_display.pack(padx=10, pady=10, fill='both', expand=True)