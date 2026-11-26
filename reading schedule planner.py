import tkinter as tk
from tkinter import messagebox


def open_planner():
    """Open a separate Toplevel window for the planner."""
    planner = tk.Toplevel(root)
    planner.title("Reading Planner")
    planner.geometry("360x280")

    tk.Label(planner, text="Total pages in the book:").grid(
        row=0, column=0, padx=10, pady=10, sticky="w")
    total_entry = tk.Entry(planner)
    total_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(planner, text="Pages you plan to read per day:").grid(
        row=1, column=0, padx=10, pady=10, sticky="w")
    daily_entry = tk.Entry(planner)
    daily_entry.grid(row=1, column=1, padx=10, pady=10)

    result_label = tk.Label(planner, text="", justify="left", fg="darkgreen")
    result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def calculate():
        try:
            total = int(total_entry.get())
            daily = int(daily_entry.get())
            if total <= 0 or daily <= 0:
                raise ValueError
        except ValueError:
            result_label.config(
                text="Please enter whole numbers greater than 0.", fg="red")
            return

        full_days = total // daily      # floor division: complete days
        remaining = total % daily       # modulo: pages left over

        text = f"Complete reading days: {full_days}\nRemaining pages: {remaining}"
        if remaining > 0:
            text += f"\n(1 extra day needed for the last {remaining} pages)"
        result_label.config(text=text, fg="darkgreen")

    tk.Button(planner, text="Calculate", command=calculate).grid(
        row=2, column=0, columnspan=2, pady=10)


root = tk.Tk()
root.title("Reading Schedule Planner")
root.geometry("340x160")

tk.Label(root, text="Reading Schedule Planner",
         font=("Arial", 14, "bold")).pack(pady=15)
tk.Button(root, text="Open Planner", command=open_planner).pack(pady=5)

root.mainloop()