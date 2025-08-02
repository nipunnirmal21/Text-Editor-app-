import tkinter as tk
from tkinter import filedialog

class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Text Editor")  # Set the window title here
        self.text_area = tk.Text(self.root)  # 'tk.text' should be 'tk.Text'
        self.text_area.pack(expand=True, fill="both") # Ensure the text area expands to fill the window

        self.menu_bar = tk.Menu(self.root)
        self.root.config(menu=self.menu_bar) # Attach the menu bar to the root window

        self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.file_menu.add_command(label="Open", command=self.open_file)
        self.file_menu.add_command(label="Save", command=self.save_file)
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Exit", command=self.root.quit)
        self.menu_bar.add_cascade(label="File", menu=self.file_menu)

        self.edit_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.edit_menu.add_command(label="Cut", command=self.cut_text)
        self.edit_menu.add_command(label="Copy", command=self.copy_text)
        self.edit_menu.add_command(label="Paste", command=self.paste_text)
        self.menu_bar.add_cascade(label="Edit", menu=self.edit_menu)

    def open_file(self):
        # The syntax for filetypes was incorrect. It should be a tuple of strings.
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if file_path:
            # You can handle exceptions here in case the file cannot be opened
            try:
                with open(file_path, "r") as file:
                    content = file.read()
                    self.text_area.delete("1.0", tk.END)
                    self.text_area.insert(tk.END, content)
            except IOError as e:
                tk.messagebox.showerror("Error", f"Could not read file: {e}")

    def save_file(self):
        # 'askopenfilename' should be 'asksaveasfilename' for saving a file.
        # The filetypes syntax was incorrect.
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if file_path:
            try:
                content = self.text_area.get("1.0", tk.END)
                # 'W' should be 'w' for write mode.
                with open(file_path, "w") as file:
                    file.write(content)
            except IOError as e:
                tk.messagebox.showerror("Error", f"Could not save file: {e}")

    def cut_text(self):
        self.text_area.event_generate("<<Cut>>")

    def copy_text(self):
        self.text_area.event_generate("<<Copy>>")

    def paste_text(self):
        self.text_area.event_generate("<<Paste>>")

# Main application
root = tk.Tk()
app = TextEditor(root)
root.mainloop()