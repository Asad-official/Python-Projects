# importing tkinter for my text editor
import tkinter as tk

from tkinter import filedialog, messagebox

# main window
root=tk.Tk()
root.title("Asad's Text Editor")
root.geometry("800x600")

#Functionality
# Create text area
text=tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica",12)
)
text.pack(expand=True,fill=tk.BOTH)

# Main Logic

# Function 1 - to create a new file
def new_file():
    text.delete(1.0,tk.END)

# Function 2 - to open a new file

def open_file():
    file_path=filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files","*.txt")]
    )

    if file_path:
        # open the file
        with open(file_path,"r") as file:
            # Clear old text
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())


# Function # save file
def save_file():
    #open save file dialoge
    file_path=filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files","*.txt")]
    )
    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,tk.END))
    messagebox.showinfo("info","File saves successfully")

# menu
menu=tk.Menu(root)
root.config(menu=menu)
file_menu=tk.Menu(menu,tearoff=0)

file_menu.add_cascade(label="File",menu=file_menu)
file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)


root.mainloop()
