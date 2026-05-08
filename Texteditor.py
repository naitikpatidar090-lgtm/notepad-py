import tkinter as tk
from tkinter import filedialog, messagebox

#main window
root = tk.Tk()
root.title('Text Editor')
root.geometry("800x600")

#create tex area
text = tk.Text(
    root,
    wrap = tk.WORD,
    font = ("Helvetica", 20)
)

#text ko puure area mai fallaya
text.pack(expand=True, fill=tk.BOTH)

# to create new file in text editor itself
def new_file():
    text.delete(1.0, tk.END)

#to open new file
def open_file():

    file_path = filedialog.askopenfilename(
        defaultextension = ".txt",
        filetypes = [("Text Files", "*.txt")]
    )
    # open selectedfile
    if file_path:
        with open(file_path, 'r') as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

# To save the file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension = ".txt",
        filetypes =[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, 'w') as file:
            file.write(text.get(1.0, tk.END))
        messagebox.showinfo("INFO", "File saved successfully!")

# to create the MENU bar
mainmenu = tk.Menu(root)
root.config(menu = mainmenu)
file_menu = tk.Menu(mainmenu)

# NEW, OPEN FILE, SAVE, EXIT 

# to add the file menu in main menu
mainmenu.add_cascade(label = "File", menu = file_menu)

file_menu.add_command(label= "New File", command = new_file)
file_menu.add_command(label="Open File", command = open_file)
file_menu.add_command(label="Save File", command = save_file)
file_menu.add_separator()
file_menu.add_command(label= "Exit", command = root.quit)

# it start and keep the window open 
root.mainloop()

