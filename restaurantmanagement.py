
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")

        self.menu_items = {
            "Fries": 2,
            "Lunchmeal": 2,
            "Burger": 3,
            "Pizza": 4,
            "Cheeseburger": 2.5,
            "Drinks": 1
        }

        self.exchange_rate = 82

        self.setup_background(root)

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        heading = ttk.Label(
            frame,
            text="Restaurant Order Management",
            font=("Arial", 20, "bold")
        )
        heading.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{item}: ${price:.2f}",
                font=("Arial", 14)
            )
            label.grid(row=i, column=0, padx=10, pady=5)

            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)

            self.menu_quantities[item] = quantity_entry

        self.currency_var = tk.StringVar()

        ttk.Label(
            frame,
            text="Currency:",
            font=("Arial", 12)
        ).grid(
            row=len(self.menu_items) + 1,
            column=0,
            padx=10,
            pady=5
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            values=["USD", "INR"],
            state="readonly"
        )
        currency_dropdown.grid(
            row=len(self.menu_items) + 1,
            column=1,
            padx=10,
            pady=5
        )

        currency_dropdown.current(0)

        self.currency_var.trace_add("write", self.update_menu_prices)

        order_button = ttk.Button(
            frame,
            text="Place Order",
            command=self.place_order
        )
        order_button.grid(
            row=len(self.menu_items) + 2,
            column=0,
            columnspan=2,
            padx=10,
            pady=10
        )

    def setup_background(self, root):
        bg_width, bg_height = 800, 600

        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()

        script_dir = Path(__file__).resolve().parent
        for image_name in (
            "background2.png",
        ):
            image_path = script_dir / image_name
            if not image_path.exists():
                continue

            try:
                original_image = tk.PhotoImage(file=str(image_path))
                background_image = original_image.subsample(
                    max(1, original_image.width() // bg_width),
                    max(1, original_image.height() // bg_height),
                )
                canvas.create_image(
                    0,
                    0,
                    anchor=tk.NW,
                    image=background_image,
                )
                canvas.image = background_image
                return
            except tk.TclError:
                continue

        canvas.configure(bg="#f0f0f0")

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()

        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item}: {symbol}{price:.2f}")

    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"

        currency = self.currency_var.get()

        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, entry in self.menu_quantities.items():
            quantity = entry.get().strip()

            if quantity.isdigit():
                quantity = int(quantity)

                price = self.menu_items[item] * rate
                cost = quantity * price

                total_cost += cost

                if quantity > 0:
                    order_summary += (
                        f"{item}: {quantity} x {symbol}{price:.2f} = "
                        f"{symbol}{cost:.2f}\n"
                    )

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"

            messagebox.showinfo("Order Placed", order_summary)

        else:
            messagebox.showerror(
                "Error",
                "Please order at least one item."
            )


if __name__ == "__main__":
    root = tk.Tk()

    app = RestaurantOrderManagement(root)

    root.geometry("800x600")

    root.mainloop()
