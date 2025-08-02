import tkinter as tk 
from tkinter import filedialog

class TextEditor:
    def __init__(self,root):
        self.root = root
        self.text_area = tk.text(self.root)
        self.text_area.pack()

        self.menu_bar = tk.Menu(self.root)
        self.file_menu = tk.Menu(self.menu_bar, tearoff=0) 
        self.file_menu.add_command(label="open", command=self.open_file)
        self.file_menu.add_command(label="save", command=self.save_file) 
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Exit" , command=self.root.quit)
        self.menu_bar.add_cascade(label="file" , menu=self.file_menu)

        
        self.edit_menu = tk.Menu(self.menu_bar, tearoff=0) 
        self.edit_menu.add_command(label="Cut", command=self.cut_text)
        self.edit_menu.add_command(label="Copy", command=self.copy_text) 
        self.edit_menu.add_command(label="Paste" , command=self.paste_text)
        self.menu_bar.add_cascade(label="Edit" , menu=self.edit_menu)

        def open_file(self):
            file_path = filedialog.askopenfilename(filetypes=[("Text files"< "*.text")])
            if file_path:
                with open(file_path, "r") as file:
                    content= file.read()
                    self.text_area.delete("1.0",tk.END)
                    self.text_area.insert(tk.END, content)

        def save_file(self):
            file_path = filedialog.askopenfilename(defaultextension=".txt", filetypes=[("Text files","*.text")])
            if file_path:
                    content = self.text_area.get("1.0",tk.END)
                    with open(file_path, "W") as file:
                        file.write(content)

        def cut_text(self):
            self.text_area.event_generate("<<Cut>>")

        def copy_text(self):
            self.text_area.event_generate("<<Copy>>")

        def paste_text(self):
            self.text_area.event_generate("<<Paste>>")

root = tk.Tk()
root.title("TextEditor")
app = TextEditor(root)
root.mainloop()



  