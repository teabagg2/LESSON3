import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Letter Writing Application")
root.geometry("600x450")
root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)

tk.Label(root, text="Write, open, edit and save your letters",
         font=("Arial", 13, "bold")).grid(row=0, column=0, pady=8)

# Text widget with a scrollbar
text_area = tk.Text(root, wrap="word", font=("Arial", 12))
text_area.grid(row=1, column=0, sticky="nsew", padx=(10, 0), pady=5)
scrollbar = tk.Scrollbar(root, command=text_area.yview)
scrollbar.grid(row=1, column=1, sticky="ns", pady=5, padx=(0, 10))
text_area.config(yscrollcommand=scrollbar.set)

status = tk.Label(root, text="New letter", anchor="w")
status.grid(row=3, column=0, columnspan=2, sticky="ew", padx=10)


def open_letter():
    path = filedialog.askopenfilename(
        title="Open a letter",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if not path:
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except OSError as e:
        messagebox.showerror("Error", f"Could not open file:\n{e}")
        return
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", content)
    status.config(text=f"Opened: {path}")


def save_letter():
    path = filedialog.asksaveasfilename(
        title="Save letter as",
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if not path:
        return
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text_area.get("1.0", tk.END))
    except OSError as e:
        messagebox.showerror("Error", f"Could not save file:\n{e}")
        return
    status.config(text=f"Saved: {path}")
    messagebox.showinfo("Saved", "Your letter was saved.")


def new_letter():
    text_area.delete("1.0", tk.END)
    status.config(text="New letter")


# Buttons carry a function as their command, laid out with grid()
button_frame = tk.Frame(root)
button_frame.grid(row=2, column=0, columnspan=2, pady=8)
tk.Button(button_frame, text="New", width=10, command=new_letter).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Open", width=10, command=open_letter).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Save As", width=10, command=save_letter).grid(row=0, column=2, padx=5)

root.mainloop()