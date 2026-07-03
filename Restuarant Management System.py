# Import tkinter for GUI and ttk for improved widgets
import tkinter as tk
from tkinter import ttk, messagebox

# Define the RestaurantOrderManagementApp class
class RestaurantOrderManagement:
    # Initialize the application
    def __init__(self, root):
        self.root = root # The main window of the app
        self.root.title("Restaurant Management App") # Set the title of the window
        
        # A dictionary to store the menu items and their base prices (in USD)
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "NUGGETS": 2,
            "DINNER MEAL": 2,
            "SPAGHETTI": 3,
            "SALAD": 5,
            "BREAKFAST MEAL": 2,
            "CHICKEN": 3,
            "LAMB CHOPS": 3,
            "STEAK": 5,
            "BOERWORS ROLL": 3,
            "RIBS": 3,
            "PASTA": 3,
            "DESSERT MEAL": 4,
            "NACHOS": 5,
            "CHEESE BURGER": 2,
            "SAUSAGE ROLL": 4,
            "WINGS": 3,
            "FISH": 2,
            "DRINKS": 2
        }
        self.exchange_rate = 82 # Exchange rate for currency conversion
        
        self.setup_background(self.root) # Set up the background image
        
        # Create a frame to hold the widgets
        frame = ttk.Frame(self.root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Heading label
        ttk.Label(
            frame, 
            text="Restaurant Order Management", 
            font=("Arial", 20, "bold")
        ).grid(row=0, columnspan=3, padx=10, pady=10)
        
        self.menu_labels = {} # To store references to menu item labels
        self.menu_quantities = {} # To store references to quantity entry widgets
        
        # Create labels and entry widgets for each menu item
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame, 
                text=f"{item} (${price}):", 
                font=("Arial", 12)
            )
            label.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = label
            
            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        # Currency selection
        self.currency_var = tk.StringVar()
        ttk.Label(
            frame, 
            text="Currency:", 
            font=("Arial", 12)
        ).grid(row=len(self.menu_items) + 1, column=0, padx=10, pady=5)
        
        # Dropdown for currency selection
        currency_dropdown = ttk.Combobox(
            frame, 
            textvariable=self.currency_var, 
            state="readonly", 
            width=18, 
            values=("USD", "ZAR")
        )
        currency_dropdown.grid(row=len(self.menu_items) + 1, column=1, padx=10, pady=5)
        currency_dropdown.current(0) # Set default currency
        
        self.currency_var.trace("w", self.update_menu_prices)
        
        # Button to place the order
        order_button = ttk.Button(
            frame, 
            text="Place Order", 
            command=self.place_order
        )
        order_button.grid(row=len(self.menu_items) + 2, columnspan=3, padx=10, pady=10)

    # Method to set up the background image
    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()

        # Note: Ensure you have a 'background.png' in the same folder 
        # or handle the exception if it doesn't exist.
        try:
            original_image = tk.PhotoImage(file="background.png")
            background_image = original_image.subsample(
                original_image.width() // bg_width, 
                original_image.height() // bg_height
            )
            canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
            canvas.image = background_image
        except tk.TclError:
            print("Warning: 'background.png' not found. Skipping background.")

    # Method to update the menu prices based on the selected currency
    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "R" if currency == "ZAR" else "$"
        rate = self.exchange_rate if currency == "ZAR" else 1
        
        for item, label in self.menu_labels.items():
            converted_price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{converted_price}):")

    # Method to place an order
    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "R" if currency == "ZAR" else "$"
        rate = self.exchange_rate if currency == "ZAR" else 1
        
        has_items = False  # Track if the user actually ordered anything

        for item, entry in self.menu_quantities.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                if quantity > 0:
                    has_items = True

                    # Calculate cost (base price * rate * quantity)
                    base_price = self.menu_items[item]
                    converted_price = base_price * rate
                    cost = quantity * converted_price
                    total_cost += cost
                    order_summary += f"{item}: {quantity} x {symbol}{converted_price} = {symbol}{cost}\n"

        if has_items:
            order_summary += f"\nTotal Cost: {symbol}{total_cost}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")

# Main block to run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.geometry("800x600") # Set the size of the window
    root.mainloop() # Start the GUI loop
