from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

# Part 1: window that grows when resized
window = Tk()
window.title("Letter Writing Application")
window.geometry("600x450")
window.rowconfigure(0, weight=1)
window.columnconfigure(0, weight=1)

# Part 5: Text editor + Frame holding two buttons
editor = Text(window, wrap="word", font=("Arial", 12))


# Part 2: open_letter() loads a chosen file
def open_letter():
    path = askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if not path:
        return
    with open(path, "r") as file:
        content = file.read()
    editor.delete("1.0", END)
    editor.insert("1.0", content)
    # Part 4: title shows the file path (f-string)
    window.title(f"Letter Writing Application - {path}")


# Part 3: save_letter() writes the text out
def save_letter():
    path = asksaveasfilename(defaultextension=".txt",
                             filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if not path:
        return
    with open(path, "w") as file:
        file.write(editor.get("1.0", END))
    # Part 4: title shows the file path (f-string)
    window.title(f"Letter Writing Application - {path}")


button_frame = Frame(window)
open_button = Button(button_frame, text="Open", command=open_letter)
save_button = Button(button_frame, text="Save", command=save_letter)

# Part 6: everything laid out with grid() and sticky
editor.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
button_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=(0, 10))
open_button.grid(row=0, column=0, padx=5, sticky="w")
save_button.grid(row=0, column=1, padx=5, sticky="w")

window.mainloop()